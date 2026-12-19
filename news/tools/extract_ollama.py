#!/usr/bin/env python3
"""Run the judgement stages (`read` + `extract`) locally via Ollama (stdlib only).

    python3 news/tools/extract_ollama.py news/queue/2026-12-08.json --model qwen3.8:27b --num-ctx 8192
    python3 news/tools/extract_ollama.py news/queue/2026-12-08.json --model qwen3.8:27b --quiet

Writes `news/items/<feed>/<batch>.json` conforming to `research/schema/finding.schema.json`
and validates with `news/tools/check.py`.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import textwrap
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
ROOT = TOOLS_DIR.parent
REPO = ROOT.parent

sys.path.insert(0, str(TOOLS_DIR))
from poll import page_index, street_vocabulary  # noqa: E402
from read import addresses_in, article_text, news_already_on, same_text  # noqa: E402
from publish import split_street  # noqa: E402
from llm import generates  # noqa: E402

EXTRACTION_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "verdict",
        "decline_reason",
        "headline_verbatim",
        "article_url",
        "event_date",
        "date_precision",
        "kind",
        "address_as_written",
        "street_number",
        "street_name_upper",
        "street_type_abbr",
        "description",
        "raw_quote",
        "locator",
        "extra",
    ],
    "properties": {
        "verdict": {"type": "string", "enum": ["publish_candidate", "decline"]},
        "decline_reason": {
            "type": ["string", "null"],
            "description": (
                "Required when verdict is 'decline'. State if headline names a private individual, "
                "story is about a person rather than a building, duplicate of an entry already on "
                "the page, paywall cutoff, or fails the 10-year building-timeline test."
            ),
        },
        "headline_verbatim": {
            "type": ["string", "null"],
            "description": "Exact verbatim article headline if publish_candidate; never edit or re-case.",
        },
        "article_url": {
            "type": ["string", "null"],
            "description": "Canonical/landed article URL if different from queued URL, else null.",
        },
        "event_date": {
            "type": ["string", "null"],
            "description": "ISO date YYYY-MM-DD (or year/phrase if day unknown); never invented.",
        },
        "date_precision": {
            "type": "string",
            "enum": ["day", "month", "year", "circa", "unknown"],
        },
        "kind": {
            "type": "string",
            "description": "Fact type: sale, construction, development, occupancy, fire, eviction, designation.",
        },
        "address_as_written": {
            "type": "string",
            "description": "Source's own address wording as written (e.g. '3300 Geary Boulevard').",
        },
        "street_number": {"type": ["string", "null"]},
        "street_name_upper": {
            "type": ["string", "null"],
            "description": "UPPERCASE street name as EAS holds it (e.g. 'GEARY').",
        },
        "street_type_abbr": {
            "type": ["string", "null"],
            "description": "EAS street type abbreviation (e.g. 'BLVD', 'ST', 'AVE').",
        },
        "description": {
            "type": "string",
            "description": "Fact re-expressed in our own words; never copy the source's sentence structure.",
        },
        "raw_quote": {
            "type": "string",
            "description": "Shortest verbatim span from the text justifying the extraction.",
        },
        "locator": {
            "type": "string",
            "description": "Section or heading in the article where the fact appears.",
        },
        "extra": {
            "type": "object",
            "description": (
                "Structured facts from the story (e.g. architect_firm_proposed, storeys_proposed, "
                "owner_entity). Keep out of building/page fields if unbuilt proposal."
            ),
        },
    },
}

SYSTEM_PROMPT = """\
You extract address-level San Francisco building facts for `know-this-place/news`.

Rules:
1. 10-year building test: Keep dated, sourced, address-level facts worth reading on a building's
   page in 10 years (sold, opened, closed, burned, landmarked, evicted, demolished, rebuilt).
   Decline passing mentions, press conferences, roundups not focused on this building/business,
   paywall cutoffs, or duplicates of entries already listed under "already on the page".
2. Privacy (buildings, not people): Never include tenants, residents, owners, victims, accused,
   or quoted individuals in output fields. Architects, builders, developers, and named firms
   are allowed. If the headline names a private individual (not an architect, builder,
   developer, or firm), you MUST decline.
3. Verbatim headline only: Never edit, trim, or re-case a headline. If unusable, decline.
4. Standing building vs. proposal: Only treat facts as established on a standing building if
   plainly stated; put proposal/permit teams and metrics in `extra` and write `description` in
   your own words (never copying the source's sentences).
"""


# --------------------------------------------------------------------------- #
# Terminal UI helpers
# --------------------------------------------------------------------------- #

def use_color() -> bool:
    return sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


def style(text: str, code: str, enabled: bool) -> str:
    return f"\033[{code}m{text}\033[0m" if enabled else text


def term_width() -> int:
    return max(60, min(120, shutil.get_terminal_size((100, 24)).columns))


def wrap_block(label: str, body: str, indent: str = "    ", width: int = 100) -> str:
    prefix = f"{indent}{label} "
    return textwrap.fill(
        body.strip(),
        width=width,
        initial_indent=prefix,
        subsequent_indent=" " * len(prefix),
        break_long_words=False,
        break_on_hyphens=False,
    )


def format_duration(seconds: float) -> str:
    if seconds < 60:
        return f"{seconds:.1f}s"
    mins, rem = divmod(int(seconds), 60)
    return f"{mins}m {rem:02d}s"


# --------------------------------------------------------------------------- #
# Reader packet + Ollama call
# --------------------------------------------------------------------------- #

def build_reader_packet(
    item: dict,
    streets: set[str],
    pages: dict[str, str],
    max_text_chars: int = 9000,
) -> tuple[str, dict, list[dict]]:
    url = item["url"]
    feed = item["feed"]
    title = item.get("title") or ""

    text, how, headline, canonical, shared = article_text(url, feed)
    effective_headline = headline or title
    effective_url = canonical or url

    hits = addresses_in(text, streets, pages) if text else []
    address_lines: list[str] = []
    for h in hits[:12]:
        existing = news_already_on(h["page"]) if h.get("page") else []
        address_lines.append(
            f"- {h['as_written']} | page={h.get('page') or 'NONE'} | "
            f"evidence={h['evidence'][:220]}"
        )
        for prior in existing[:5]:
            address_lines.append(f"    already on the page: {prior[:160]}")

    clipped_text = text[:max_text_chars] + ("…" if len(text) > max_text_chars else "")

    packet = "\n".join([
        f"Feed: {feed} ({item.get('outlet', feed)})",
        f"Queued title: {title}",
        f"Queued URL: {url}",
        f"Published: {item.get('published') or 'unknown'}",
        f"Fetch status: {how}",
        f"Detected article headline (<h1>): {effective_headline}",
        f"Canonical/landed URL: {effective_url}",
        *(
            [f"Share title (og:title, info only): {shared}"]
            if shared and not same_text(shared, effective_headline)
            else []
        ),
        "Addresses found in article:",
        *(address_lines or ["- (none detected)"]),
        "Article text (bounded):",
        clipped_text or "(no text retrieved)",
    ])
    meta = {
        "how": how,
        "text_chars": len(text),
        "packet_chars": len(packet),
        "effective_headline": effective_headline,
        "effective_url": effective_url,
        "mention_count": len(hits),
    }
    return packet, meta, hits


def classify_item(
    packet: str,
    *,
    model: str,
    num_ctx: int,
    host: str = "http://localhost:11434",
    think: bool | None = None,
    timeout: int = 240,
) -> tuple[dict, dict]:
    """Returns (parsed_json, timing_stats)."""
    payload: dict = {
        "model": model,
        "stream": False,
        "format": EXTRACTION_SCHEMA,
        "options": {
            "temperature": 0.0,
            "num_ctx": num_ctx,
        },
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": packet},
        ],
    }
    if think is not None:
        payload["think"] = think

    t0 = time.monotonic()
    req = urllib.request.Request(
        f"{host.rstrip('/')}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw_body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise RuntimeError(f"Ollama HTTP {exc.code}: {detail[:300]}") from exc

    elapsed = time.monotonic() - t0
    eval_count = raw_body.get("eval_count") or 0
    eval_dur_ns = raw_body.get("eval_duration") or 0
    prompt_eval_count = raw_body.get("prompt_eval_count") or 0
    tok_per_sec = (eval_count / (eval_dur_ns / 1e9)) if eval_dur_ns > 0 and eval_count else 0.0

    stats = {
        "elapsed": elapsed,
        "prompt_tokens": prompt_eval_count,
        "eval_tokens": eval_count,
        "tok_per_sec": tok_per_sec,
    }

    content = ((raw_body.get("message") or {}).get("content") or "").strip()
    if not content:
        raise RuntimeError("Ollama returned empty message content")
    parsed = json.loads(content)
    if not isinstance(parsed, dict):
        raise RuntimeError("Ollama JSON output was not an object")
    return parsed, stats


def build_findings_doc(
    *,
    feed_id: str,
    batch_name: str,
    read_on: str,
    queue_file: str,
    records: list[tuple[dict, dict, dict]],
) -> dict:
    """Build a findings JSON matching `research/schema/finding.schema.json`."""
    findings = []
    seq = 0
    total_mentions = 0
    decline_notes: list[str] = []

    for q_item, ext, meta in records:
        total_mentions += meta.get("mention_count", 0)
        final_url = ext.get("article_url") or meta["effective_url"] or q_item["url"]
        final_headline = (
            ext.get("headline_verbatim")
            or meta["effective_headline"]
            or q_item.get("title")
            or ""
        )
        outlet = q_item.get("outlet") or feed_id
        ev_date = (
            ext.get("event_date")
            or (q_item.get("published") or "")[:10]
            or read_on
        ).strip()

        verdict = ext.get("verdict") or "decline"
        if verdict != "publish_candidate":
            reason = ext.get("decline_reason") or "Declined during extraction."
            decline_notes.append(f"{final_headline or final_url}: {reason}")
            continue

        seq += 1
        finding_id = f"{batch_name}-{seq:04d}"
        addr_written = (ext.get("address_as_written") or "").strip() or "(unspecified address)"
        precision = ext.get("date_precision") or "day"
        if precision not in ("day", "month", "year", "circa", "unknown"):
            precision = "day"

        finding_obj: dict = {
            "id": finding_id,
            "date": ev_date,
            "date_precision": precision,
            "kind": (ext.get("kind") or "development").strip(),
            "address_as_written": addr_written,
            "description": (ext.get("description") or "").strip(),
            "citation": {
                "label": f"{outlet}, “{final_headline},” {ev_date}",
                "url": final_url,
                "locator": (ext.get("locator") or "article body").strip(),
            },
            "raw": {
                "text": (ext.get("raw_quote") or "")[:500],
            },
            "confidence": "medium",
            "resolution": {
                "status": "unresolved",
            },
            "publish": {
                "status": "pending",
                "note": f"Queued from {queue_file}; run resolve_eas.py + seed-list + publish.",
            },
        }

        st_num = (ext.get("street_number") or "").strip()
        st_name, st_type = split_street((ext.get("street_name_upper") or "").strip(),
                                        (ext.get("street_type_abbr") or "").strip() or None)
        st_type = (st_type or "").upper()
        extra = ext.get("extra") if isinstance(ext.get("extra"), dict) else {}

        if st_num:
            finding_obj["street_number"] = st_num
        if st_name:
            finding_obj["street_name"] = st_name
        if st_type:
            finding_obj["street_type"] = st_type
        if extra:
            finding_obj["extra"] = extra

        findings.append(finding_obj)

    summary_note = f"Extracted from {queue_file}."
    if decline_notes:
        summary_note += " Declined: " + " | ".join(decline_notes)

    return {
        "source_id": feed_id,
        "batch": batch_name,
        "read_on": read_on,
        "notes": f"{len(records)} queued item(s) read; {len(findings)} finding(s) kept.",
        "coverage": {
            "unit": "articles",
            "examined": len(records),
            "mentions": total_mentions,
            "remaining": "Nothing outstanding on this batch.",
            "note": summary_note,
        },
        "findings": findings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("queue_path", help="Path to a queue JSON file (e.g., news/queue/2026-12-08.json)")
    ap.add_argument("--model", default="qwen3.8:27b", help="Ollama model tag on Mac Studio")
    ap.add_argument("--host", default="http://localhost:11434", help="Ollama server base URL")
    ap.add_argument("--num-ctx", type=int, default=8192, help="Per-call context window")
    ap.add_argument("--max-chars", type=int, default=9000, help="Max article chars passed per call")
    ap.add_argument("--limit", type=int, default=0, help="Process at most N queued items")
    ap.add_argument("--feed", action="append", default=[], help="Filter to specific feed id(s)")
    ap.add_argument("--batch", default=date.today().isoformat(), help="Batch id (e.g. 2026-12-08)")
    ap.add_argument("--read-on", default=date.today().isoformat(), help="Read date YYYY-MM-DD")
    ap.add_argument("--no-think", action="store_true", help="Disable thinking mode if supported")
    ap.add_argument("--timeout", type=int, default=240, help="Per-request Ollama timeout in seconds")
    ap.add_argument("--quiet", action="store_true", help="Less per-item detail; show only verdicts")
    ap.add_argument("--skip-check", action="store_true", help="Skip running news/tools/check.py")
    ap.add_argument("--wedge-after", type=int, default=3,
                    help="After this many failures in a row, check the model still "
                         "answers at all; if not, stop reading (exit 3)")
    ap.add_argument("--failed-out", type=Path, default=None,
                    help="Write the queued items whose extraction failed to this JSON "
                         "file (a list), so they can stay queued for the next run")
    args = ap.parse_args()

    color = use_color()
    width = term_width()

    q_path = Path(args.queue_path)
    queue_data = json.loads(q_path.read_text(encoding="utf-8"))
    items = [
        i for i in queue_data.get("items", [])
        if not args.feed or i.get("feed") in args.feed
    ]
    if args.limit:
        items = items[: args.limit]

    pages = page_index()
    streets = {s.lower() for s in street_vocabulary(pages)}

    run_start = time.monotonic()
    counts = {"publish_candidate": 0, "decline": 0, "error": 0}
    failed: list[dict] = []
    by_feed: dict[str, list[tuple[dict, dict, dict]]] = {}

    print(
        style(
            f"=== Extracting {len(items)} queued item(s) via {args.model} "
            f"(num_ctx={args.num_ctx}, max_chars={args.max_chars}) ===",
            "1;36",
            color,
        ),
        flush=True,
    )

    streak: list[dict] = []     # the items of the current run of failures
    wedged = False
    for idx, item in enumerate(items, 1):
        if len(streak) >= args.wedge_after > 0:
            why = generates(args.host, args.model)
            if why:
                # The failures were the model's, not the stories': hand them
                # and every story not yet read back as untried, so the queue
                # keeps them without spending one of their attempts.
                wedged = True
                untried = streak + items[idx - 1:]
                failed = [f for f in failed if not any(f is u for u in streak)]
                failed += [{**u, "untried": True} for u in untried]
                print(style(f"\n{why}: stopping with {len(untried)} item(s) untried",
                            "1;31", color), file=sys.stderr, flush=True)
                break
            streak = []
        feed_id = item["feed"]
        title = item.get("title") or "(untitled)"
        item_t0 = time.monotonic()

        header = f"[{idx}/{len(items)}] {style(feed_id, '1;34', color)} — {title}"
        print(f"\n{header}", flush=True)

        if not args.quiet:
            print(f"    · reading article & scanning addresses...", flush=True)

        packet, meta, hits = build_reader_packet(item, streets, pages, max_text_chars=args.max_chars)
        read_sec = time.monotonic() - item_t0

        hit_summary = (
            ", ".join(
                f"{h['as_written']} ({'page' if h.get('page') else 'no-page'})"
                for h in hits[:4]
            )
            + (f" +{len(hits) - 4} more" if len(hits) > 4 else "")
            if hits
            else "none"
        )

        if not args.quiet:
            print(
                f"    · read via {meta['how']} ({meta['text_chars']} chars, {read_sec:.1f}s) "
                f"| addresses: {hit_summary}",
                flush=True,
            )
            print(
                f"    · querying {args.model} ({meta['packet_chars']} prompt chars)...",
                flush=True,
            )

        try:
            ext, stats = classify_item(
                packet,
                model=args.model,
                num_ctx=args.num_ctx,
                host=args.host,
                think=False if args.no_think else None,
                timeout=args.timeout,
            )
        except Exception as exc:
            counts["error"] += 1
            failed.append(item)
            streak.append(item)
            err_sec = time.monotonic() - item_t0
            print(
                style(f"    ✗ ERROR after {format_duration(err_sec)}: {exc}", "1;31", color),
                file=sys.stderr,
                flush=True,
            )
            ext = {
                "verdict": "decline",
                "decline_reason": f"Extraction error: {exc}",
                "headline_verbatim": meta["effective_headline"],
                "description": f"Failed during local Ollama extraction: {exc}",
            }
            by_feed.setdefault(feed_id, []).append((item, ext, meta))
            continue

        streak = []
        verdict = ext.get("verdict") or "decline"
        total_item_sec = time.monotonic() - item_t0
        avg_sec = (time.monotonic() - run_start) / idx
        eta_sec = avg_sec * (len(items) - idx)

        speed_bits = [f"llm {format_duration(stats['elapsed'])}", f"total {format_duration(total_item_sec)}"]
        if stats["tok_per_sec"] > 0:
            speed_bits.append(f"{stats['tok_per_sec']:.1f} tok/s")
        if stats["prompt_tokens"] or stats["eval_tokens"]:
            speed_bits.append(f"in={stats['prompt_tokens']} out={stats['eval_tokens']}")
        speed_bits.append(f"ETA {format_duration(eta_sec)}")
        timing_line = " | ".join(speed_bits)

        if verdict == "publish_candidate":
            counts["publish_candidate"] += 1
            badge = style("PUBLISH CANDIDATE", "1;32", color)
            print(f"    ✓ {badge}  ({timing_line})", flush=True)
            addr_disp = ext.get("address_as_written") or "(none)"
            kind_disp = ext.get("kind") or "development"
            date_disp = ext.get("event_date") or "?"
            print(
                f"      address: {addr_disp}  |  kind: {kind_disp}  |  date: {date_disp}",
                flush=True,
            )
            if ext.get("description") and not args.quiet:
                print(wrap_block("note:", ext["description"], indent="      ", width=width), flush=True)
        else:
            counts["decline"] += 1
            badge = style("DECLINE", "33", color)
            print(f"    – {badge}  ({timing_line})", flush=True)
            reason = ext.get("decline_reason") or "Declined during extraction."
            if not args.quiet:
                print(wrap_block("reason:", reason, indent="      ", width=width), flush=True)

        by_feed.setdefault(feed_id, []).append((item, ext, meta))
        if idx < len(items):
            time.sleep(0.5)

    print("\n" + "=" * min(width, 72), flush=True)
    print(
        f"Done in {format_duration(time.monotonic() - run_start)} — "
        f"{style(str(counts['publish_candidate']) + ' candidate(s)', '1;32', color)}, "
        f"{counts['decline']} declined, {counts['error']} error(s).",
        flush=True,
    )

    for feed_id, records in by_feed.items():
        out_dir = ROOT / "items" / feed_id
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{args.batch}.json"
        doc = build_findings_doc(
            feed_id=feed_id,
            batch_name=args.batch,
            read_on=args.read_on,
            queue_file=str(q_path),
            records=records,
        )
        out_file.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote {out_file.relative_to(REPO)} ({len(doc['findings'])} finding(s))", flush=True)

    if args.failed_out:
        args.failed_out.write_text(json.dumps(failed, indent=2, ensure_ascii=False) + "\n",
                                   encoding="utf-8")

    if not args.skip_check:
        subprocess.run([sys.executable, str(TOOLS_DIR / "check.py")], check=False)

    return 3 if wedged else 0


if __name__ == "__main__":
    sys.exit(main())
