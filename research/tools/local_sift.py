#!/usr/bin/env python3
"""A local model's first read of newspaper passages: keep or drop, before a hand read.

`ocr_mentions.py extract` turns a title's OCR into windows around numbered
addresses, and a run then reads the surviving passages by hand. This tool puts
a model running on the machine itself (Ollama) in front of that hand read: it
merges the windows into passages exactly as the hand-read runs did, asks the
model KEEP or DROP for each, and writes one verdict per line. The run that
follows reads the KEEPs.

    python3 research/tools/local_sift.py <corpus-dir> --windows <corpus-dir>/windows.jsonl \
        [--already <corpus-dir>/windows-read.jsonl] [--model qwen3.8:27b] \
        [--out <corpus-dir>/sift.jsonl]
    python3 research/tools/local_sift.py <corpus-dir> --summary [--out ...]

What it is for, and what it is not for:

  - **It decides what gets read, never what gets published.** A KEEP is a
    passage for a run to read; nothing a local model says reaches a findings
    file or a page. Its reason is a note for the reader, not evidence.
  - **Its use is the windows the filter throws away.** The advertisement and
    advertiser rules drop three quarters of a community paper's mentions
    unread, and `--rescue` only wins back the ones with a strong event word.
    Extract with `--keep-ads --advertiser 100000`, pass the windows a run has
    already read as `--already`, and the model reads the rest.
  - **Measured, 2026-12-07, qwen3.8:27b, the Bernal Heights papers** (446
    passages a run had read by hand, 62 findings): it kept the passage behind
    57 of the 61 findings that sit in a passage and dropped 206 of the 446.
    The four it lost were advertisements read as evidence that a shop was
    there. So a DROP loses about one thin fact in fifteen; do not use it where
    that matters, and re-measure before trusting another model or prompt
    (the prompt below is the measured one; change it and the numbers go).

The run is resumable: verdicts are appended as they are made and a passage
already in --out is skipped, so start it under nohup and start it again if it
stops. Stdlib only. The output holds source text, so it stays in the corpus
directory, which is not committed.
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ocr_mentions  # noqa: E402

# Passages are cut the way the hand-read newspaper runs cut them: mentions
# within GAP characters are one passage, with BEFORE and AFTER of context.
GAP, BEFORE, AFTER = 450, 260, 340

PROMPT = '''You are the first reader for a website that records the history of San Francisco buildings, address by address. Below is a passage of OCR text from a neighborhood newspaper (%s), cut out around these printed addresses: %s. The OCR has errors and the passage may start and end mid-sentence.

Decide whether a careful researcher should read this passage. Answer KEEP if it may state something that happened to a building or site at a specific address or named place: a building built, opened, dedicated, moved, burned, demolished, renovated or converted; a housing development begun or finished; or a business, shop, restaurant, church, school, club or other institution opening, closing, moving or operating at an address, including a profile or history of one.

Answer DROP if it is only: someone's home address (members, officers, contacts, letters to the editor); a meeting or event location with nothing about the building; a garage sale, open studio or yard sale list; a real estate "sold" or "for sale" list; a plain advertisement, coupon or directory listing with no event or history; a crime report or traffic item.

When in doubt, answer KEEP: a wrongly kept passage costs little, a wrongly dropped one loses a fact.

Passage:
"""
%s
"""

Output only JSON: {"reason": "<at most 15 words>", "verdict": "KEEP" or "DROP"}'''


def passages(corpus: Path, windows: Path, already: Path | None) -> list[dict]:
    """Windows merged into passages, minus any a run has already read."""
    read = set()
    if already:
        for line in already.read_text().splitlines():
            w = json.loads(line)
            read.add((w["issue"], w["offset"]))
    by_issue = collections.defaultdict(list)
    for line in windows.read_text().splitlines():
        w = json.loads(line)
        by_issue[w["issue"]].append(w)
    out = []
    for issue in sorted(by_issue, key=lambda i: (by_issue[i][0].get("date", ""), i)):
        text = ocr_mentions.normalise((corpus / "raw" / f"{issue}.txt").read_text(errors="replace"))
        mentions = sorted(by_issue[issue], key=lambda w: w["offset"])
        groups = [[mentions[0]]]
        for m in mentions[1:]:
            if m["offset"] - groups[-1][-1]["offset"] < GAP:
                groups[-1].append(m)
            else:
                groups.append([m])
        for g in groups:
            if all((issue, m["offset"]) in read for m in g):
                continue
            a = max(0, g[0]["offset"] - BEFORE)
            b = min(len(text), g[-1]["offset"] + AFTER)
            out.append({"key": f"{issue}@{g[0]['offset']}", "issue": issue,
                        "date": g[0].get("date", "")[:7],
                        "addrs": [m["as_written"] for m in g], "text": text[a:b]})
    return out


def ask(model: str, host: str, p: dict) -> tuple[str, str]:
    body = {"model": model, "stream": False, "think": False, "format": "json",
            "messages": [{"role": "user",
                          "content": PROMPT % (p["date"], ", ".join(p["addrs"]), p["text"])}],
            "options": {"temperature": 0, "num_ctx": 8192, "num_predict": 200}}
    req = urllib.request.Request(f"{host}/api/chat", json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    reply = json.load(urllib.request.urlopen(req, timeout=1800))
    answer = json.loads(reply["message"]["content"])
    verdict = str(answer.get("verdict", "")).upper()
    # Anything that is not a clear DROP is read by hand: doubt keeps.
    return ("DROP" if verdict == "DROP" else "KEEP"), str(answer.get("reason", ""))


def summary(out: Path) -> None:
    rows = [json.loads(line) for line in out.read_text().splitlines()]
    counts = collections.Counter(r["verdict"] for r in rows)
    print(f"{len(rows)} passages: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    print(f"{sum(r['secs'] for r in rows) / 60:.0f} minutes of model time")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("corpus")
    ap.add_argument("--windows")
    ap.add_argument("--already", help="windows a run has already read by hand; not asked again")
    ap.add_argument("--out")
    ap.add_argument("--model", default="qwen3.8:27b")
    ap.add_argument("--host", default="http://localhost:11434")
    ap.add_argument("--summary", action="store_true")
    args = ap.parse_args()
    corpus = Path(args.corpus)
    out = Path(args.out) if args.out else corpus / "sift.jsonl"
    if args.summary:
        summary(out)
        return 0
    if not args.windows:
        ap.error("--windows is required")
    todo = passages(corpus, Path(args.windows), Path(args.already) if args.already else None)
    done = set()
    if out.exists():
        done = {json.loads(line)["key"] for line in out.read_text().splitlines()}
    print(f"{len(todo)} passages, {len(done)} already judged", file=sys.stderr)
    with out.open("a") as f:
        for p in todo:
            if p["key"] in done:
                continue
            t = time.time()
            try:
                verdict, reason = ask(args.model, args.host, p)
            except Exception as exc:  # noqa: BLE001 — a failed call is read by hand
                verdict, reason = "KEEP", f"model call failed: {exc!r}"[:120]
            f.write(json.dumps(dict(p, verdict=verdict, reason=reason, model=args.model,
                                    secs=round(time.time() - t, 1)), ensure_ascii=False) + "\n")
            f.flush()
    summary(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
