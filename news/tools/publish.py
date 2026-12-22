#!/usr/bin/env python3
"""Stages 4 and 5 of the news pipeline as code: resolve, seed, publish, grid.

    python3 news/tools/publish.py resolve  <batch>   # resolve_eas.py apply, per items file
    python3 news/tools/publish.py manifest <batch>   # research/manifests/news-<batch>.json
    python3 news/tools/publish.py seed     <batch>   # seed-list; a refusal stays pending
    python3 news/tools/publish.py publish  <batch>   # entries, sources, building fields
    python3 news/tools/publish.py grid               # the homepage's twelve cards
    python3 news/tools/publish.py all      <batch>   # the five, in that order

A batch is the items files `news/items/*/<batch>.json`. `--all-pending` adds
every finding still `pending` anywhere under news/items/ (the first rung of the
skill's ladder: work already read and resolved is the cheapest to finish).

Everything mechanical is done here by rule, from news/AGENTS.md and
news/PIPELINE.md. The two judgements a rule cannot make — whether a headline
names a private individual, and what the article plainly states about a
standing building — go to the local model (`llm.py`) one finding at a time, and
every answer it gives is checked against the article before it is written: a
name the article does not print is dropped, a year it does not print is dropped.
When in doubt this script leaves a finding `pending` with the reason, never
forces it onto a page.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import urllib.parse
from datetime import date
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
NEWS = TOOLS.parent
REPO = NEWS.parent
ITEMS = NEWS / "items"
MANIFESTS = REPO / "research" / "manifests"
STATE = REPO / ".cache" / "news-routine"
HOMEPAGE = REPO / "index.html"
GRID_SIZE = 12

sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(REPO / "scripts"))
sys.path.insert(0, str(REPO / "research" / "tools"))

STREET_TYPES = {
    "STREET": "ST", "ST": "ST", "AVENUE": "AVE", "AVE": "AVE", "BOULEVARD": "BLVD",
    "BLVD": "BLVD", "ROAD": "RD", "RD": "RD", "DRIVE": "DR", "DR": "DR", "PLACE": "PL",
    "PL": "PL", "COURT": "CT", "CT": "CT", "LANE": "LN", "LN": "LN", "TERRACE": "TER",
    "TER": "TER", "WAY": "WAY", "ALLEY": "ALY", "ALY": "ALY", "PLAZA": "PLZ",
    "PLZ": "PLZ", "HIGHWAY": "HWY", "HWY": "HWY", "CIRCLE": "CIR", "CIR": "CIR",
}


def log(msg: str) -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------- #
# Loading and saving items files
# --------------------------------------------------------------------------- #

class Batch:
    """The items files a run works on, and the findings in them."""

    def __init__(self, batch: str | None, all_pending: bool):
        self.batch = batch
        self.docs: dict[Path, dict] = {}
        self.dirty: set[Path] = set()
        if batch:
            for p in sorted(ITEMS.glob(f"*/{batch}.json")):
                self.docs[p] = json.loads(p.read_text(encoding="utf-8"))
        if all_pending:
            for p in sorted(ITEMS.glob("*/*.json")):
                if p in self.docs:
                    continue
                doc = json.loads(p.read_text(encoding="utf-8"))
                if any(retryable(f) for f in doc.get("findings", [])):
                    self.docs[p] = doc

    def batch_files(self) -> list[Path]:
        return [p for p in self.docs if self.batch and p.name == f"{self.batch}.json"]

    def findings(self):
        for p, doc in self.docs.items():
            for f in doc.get("findings", []):
                yield p, doc, f

    def reload(self, p: Path) -> None:
        self.docs[p] = json.loads(p.read_text(encoding="utf-8"))

    def touch(self, p: Path) -> None:
        self.dirty.add(p)

    def save(self) -> None:
        for p in sorted(self.dirty):
            p.write_text(json.dumps(self.docs[p], indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8")
        self.dirty.clear()


def pending(f: dict) -> bool:
    """Pending, or no verdict at all (a run that died mid-decision)."""
    return (f.get("publish") or {}).get("status") in (None, "pending")


# The pending notes a script may retry: none at all, the extractor's own, or a
# blocker this script recorded that changes with time (the resolver, the
# seeder, the model being down). Anything else is a person's or an agent's
# judgement — "a complex, not a building", "the range spans three parcels" —
# and the finding stays where they left it. A script that re-decided those
# would publish exactly what someone had already declined to publish.
RETRYABLE = ("Queued from ", "The resolver did not place this address",
             "No page at ", "The local model could not judge")


def retryable(f: dict) -> bool:
    if not pending(f):
        return False
    note = (f.get("publish") or {}).get("note") or ""
    return not note or note.startswith(RETRYABLE)


def set_publish(f: dict, status: str, note: str) -> None:
    pub = f.setdefault("publish", {})
    pub["status"] = status
    pub["note"] = note


def feeds() -> dict[str, dict]:
    return {f["id"]: f for f in
            json.loads((NEWS / "feeds.json").read_text(encoding="utf-8"))["feeds"]}


def page_dir(path: str) -> Path:
    return REPO / path.strip("/")


def load_page(path: str) -> dict | None:
    try:
        return json.loads((page_dir(path) / "data.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def save_page(path: str, rec: dict) -> None:
    (page_dir(path) / "data.json").write_text(
        json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- #
# Stage 4: resolve
# --------------------------------------------------------------------------- #

def split_street(name: str, stype: str | None) -> tuple[str, str | None]:
    """'3RD STREET' + 'ST' -> ('3RD', 'ST'). The extractor sometimes leaves the
    type on the name, which matches no EAS street."""
    words = (name or "").upper().replace(".", "").split()
    if len(words) > 1 and words[-1] in STREET_TYPES:
        return " ".join(words[:-1]), (stype or STREET_TYPES[words[-1]]).upper()
    return (name or "").upper(), (stype.upper() if stype else stype)


def normalise_streets(b: Batch) -> None:
    for p, _doc, f in b.findings():
        if not retryable(f) or not f.get("street_name"):
            continue
        name, stype = split_street(f["street_name"], f.get("street_type"))
        if (name, stype) != (f.get("street_name"), f.get("street_type")):
            f["street_name"] = name
            if stype:
                f["street_type"] = stype
            b.touch(p)
    b.save()


def cmd_resolve(b: Batch, today: str) -> None:
    """`resolve_eas.py apply` on this batch's files, as the module documents.

    An older file is never re-applied whole: `apply` recomputes every finding in
    it, published ones included. Its still-unresolved pending findings are
    re-decided one by one through the resolver's own `decide` instead — the
    "could not join" reason is a condition that changes over time."""
    normalise_streets(b)
    for p in b.batch_files():
        if not b.docs[p].get("findings"):
            continue
        log(f"resolve: {p.relative_to(REPO)}")
        subprocess.run([sys.executable, str(REPO / "research/tools/resolve_eas.py"),
                        "apply", str(p), "--on", today], check=True, cwd=REPO)
        b.reload(p)
    # A finding held by a person's note is not this script's to publish, but the
    # resolver's half of a "could not join" blocker changes over time: say so
    # when it now resolves, and leave the decision with whoever wrote the note.
    held = []
    for p in sorted(ITEMS.glob("*/*.json")):
        for f in json.loads(p.read_text(encoding="utf-8")).get("findings", []):
            if pending(f) and not retryable(f) and \
                    (f.get("resolution") or {}).get("status") != "resolved":
                held.append(f)
    if held:
        import resolve_eas  # noqa: E402
        city = resolve_eas.load_city({"findings": held})
        for f in held:
            res = resolve_eas.decide(city, f, today)
            if res.get("status") == "resolved":
                log(f"resolve: HELD {f['id']} ({f['address_as_written']}) now resolves to "
                    f"{res.get('path')} — its pending note is a person's judgement; "
                    "re-read it before publishing")
    older = [(p, f) for p, _d, f in b.findings()
             if p not in b.batch_files() and retryable(f)
             and (f.get("resolution") or {}).get("status") == "unresolved"
             and not (f.get("resolution") or {}).get("by_hand")]
    if not older:
        return
    import resolve_eas  # noqa: E402 — only needed here
    city = resolve_eas.load_city({"findings": [f for _p, f in older]})
    for p, f in older:
        res = resolve_eas.decide(city, f, today)
        res.pop("_set_conflict", None)
        f["resolution"] = res
        b.touch(p)
        log(f"resolve: re-checked {f['id']} ({f['address_as_written']}) → {res['status']}")
    b.save()


# --------------------------------------------------------------------------- #
# Stage 5a: the manifest and the seeder
# --------------------------------------------------------------------------- #

def manifest_path(batch: str) -> Path:
    return MANIFESTS / f"news-{batch}.json"


def cmd_manifest(b: Batch) -> Path | None:
    """The parcels with no page yet, built by the resolver's own `build_manifest`
    — numbers, lead, APN, area and street slug all come from the resolution and
    EAS, never from the number the story printed, and a condominium or an
    airspace building is written the way the seeder expects."""
    import resolve_eas  # noqa: E402
    live = [f for _p, _d, f in b.findings() if retryable(f)
            and (f.get("resolution") or {}).get("status") == "resolved"]
    out = manifest_path(b.batch)
    if not live:
        log("manifest: nothing resolved and pending")
        return None
    city = resolve_eas.load_city({"findings": live})
    entries = resolve_eas.build_manifest(city, {"findings": live})
    for e in entries:                       # the check PIPELINE.md asks for
        paths = {f["resolution"]["path"] for f in live
                 if f["resolution"].get("apn") == e["apn"]}
        want = f"/{e['city']}/{e['area']}/{e['street_slug']}/"
        if not any(pth.startswith(want) for pth in paths):
            raise SystemExit(f"manifest: entry for {e['apn']} lands at {want}, "
                             f"but its findings resolved to {sorted(paths)}")
    if not entries:
        log("manifest: every resolved parcel already has a page")
        if out.exists():
            out.unlink()
        return None
    if out.exists():                        # a second pass the same batch: keep both
        have = json.loads(out.read_text(encoding="utf-8"))
        known = {e["apn"] for e in entries}
        entries = sorted([e for e in have if e["apn"] not in known] + entries,
                         key=lambda e: e["apn"])
    out.write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    log(f"manifest: {len(entries)} parcel(s) → {out.relative_to(REPO)}")
    return out


def seed_state_path(batch: str) -> Path:
    return STATE / f"seed-{batch}.json"


def cmd_seed(b: Batch, today: str) -> dict:
    """seed-list, then each manifest parcel's outcome: created, already there,
    or refused with the seeder's own words."""
    out = manifest_path(b.batch)
    state = {"created": [], "refused": {}}
    if not out.exists():
        return state
    entries = json.loads(out.read_text(encoding="utf-8"))
    before = {e["apn"]: page_exists_for(b, e["apn"]) for e in entries}
    # seed-list caches its roll, historic and permit fetches under the
    # manifest's name, not its contents, and reuses them whole: a second pass
    # on a batch whose manifest grew would read the first pass's rows and
    # refuse every new parcel as "no roll row". Start those three fresh.
    tag = re.sub(r"[^a-z0-9]+", "-", out.stem.lower()).strip("-")
    for stale in (REPO / ".cache").glob(f"*__{tag}.json*"):
        if stale.name.split("__", 1)[0].startswith(("roll", "historic", "permits")):
            stale.unlink()
    proc = subprocess.run(
        [sys.executable, "scripts/seed_pages.py", "seed-list", "--manifest",
         str(out.relative_to(REPO)), "--retrieved", today],
        cwd=REPO, capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    sys.stdout.write(proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"seed-list failed ({proc.returncode})")
    lines = [ln.strip() for ln in proc.stderr.splitlines() if ln.strip()]
    mine = {(f.get("resolution") or {}).get("apn") for _p, _d, f in b.findings()}
    for e in entries:
        if e["apn"] not in mine:
            continue                        # an earlier pass's parcel
        if page_exists_for(b, e["apn"]):
            if not before[e["apn"]]:
                state["created"].append(e["apn"])
            continue
        said = [ln for ln in lines if e["apn"] in ln and "skipped" in ln]
        state["refused"][e["apn"]] = (said[0] if said else
                                      "seed-list wrote no page for this parcel "
                                      "and printed no reason")
    STATE.mkdir(parents=True, exist_ok=True)
    seed_state_path(b.batch).write_text(json.dumps(state, indent=1) + "\n",
                                        encoding="utf-8")
    log(f"seed: {len(state['created'])} page(s) created, "
        f"{len(state['refused'])} parcel(s) refused")
    return state


def page_exists_for(b: Batch, apn: str) -> bool:
    paths = {f["resolution"]["path"] for _p, _d, f in b.findings()
             if (f.get("resolution") or {}).get("apn") == apn
             and f["resolution"].get("path")}
    return any((page_dir(p) / "data.json").exists() for p in paths)


# --------------------------------------------------------------------------- #
# Stage 5b: the entry, the citation and the building's own fields
# --------------------------------------------------------------------------- #

LABEL = re.compile(r"^(?P<outlet>.*?), “(?P<headline>.*),” (?P<date>[^“”]+)$", re.S)
BUILDING_FIELDS = ("name", "former_name", "architect", "builder", "developer", "completed")
FIELD_WORDS = {"name": "name", "former_name": "former name", "architect": "architect",
               "builder": "builder", "developer": "developer", "completed": "completion year"}
# A person or firm is only taken for a role the article gives it, in words
# within a sentence of the name: an owner or buyer is not a developer.
ROLE_WORDS = {
    "architect": r"architect|design(?:ed|s|er|ing)?\b",
    "builder": r"buil(?:t|der|ders)\b|contractor|construct(?:ed|ion)",
    "developer": r"develop(?:ed|er|ers|ment)?\b",
}


def stated_in_role(body: str, value: str, field: str) -> bool:
    pat = ROLE_WORDS.get(field)
    if not pat:
        return True
    v = norm_text(value)
    start = body.find(v)
    while start != -1:
        window = body[max(0, start - 120): start + len(v) + 120]
        if re.search(pat, window):
            return True
        start = body.find(v, start + 1)
    return False


# A finding of these kinds is about a building that does not stand yet, so its
# team goes nowhere but `extra` whatever the model says (news/AGENTS.md).
PROPOSAL = re.compile(r"permit|propos|plan|filed|filing|entitle|application|pitch",
                      re.I)

JUDGE_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["headline_names_private_individual", "people_in_headline",
                 "relays_another_outlet", "original_outlet", "about_standing_building",
                 "duplicate_of", "building"],
    "properties": {
        "headline_names_private_individual": {"type": "boolean"},
        "people_in_headline": {
            "type": "array",
            "items": {"type": "object", "additionalProperties": False,
                      "required": ["name", "role"],
                      "properties": {"name": {"type": "string"},
                                     "role": {"type": "string"}}}},
        "relays_another_outlet": {"type": "boolean"},
        "original_outlet": {"type": ["string", "null"]},
        "about_standing_building": {"type": "boolean"},
        "duplicate_of": {"type": ["integer", "null"]},
        "building": {
            "type": "object", "additionalProperties": False,
            "required": list(BUILDING_FIELDS),
            "properties": {k: {"type": ["integer", "null"]} if k == "completed"
                           else {"type": ["string", "null"]} for k in BUILDING_FIELDS}},
    },
}

JUDGE_SYSTEM = """\
You check one news story before its headline goes on a San Francisco building's
page in `know-this-place`. These pages describe buildings, never the people in them.

Answer five questions, in JSON.

1. headline_names_private_individual: does the HEADLINE name any person who is not
   an architect, builder or developer acting professionally? Tenants, residents,
   owners, buyers, sellers, victims, the accused, restaurateurs, shop owners,
   officials, quoted people: all private for this purpose, and so is a private
   person who developed their own building. Companies, firms, agencies and
   building names are not people. List every person named in the headline in
   people_in_headline with their role in the story.
2. relays_another_outlet: does the story say it is passing on ANOTHER outlet's
   reporting ("as first reported by …", "according to the Chronicle", "the outlet
   reports")? Name that outlet in original_outlet. false when the outlet did its
   own reporting, even if it quotes press releases or public records.
3. about_standing_building: is the story's fact about a building that physically
   stands at the address today (sold, opened, leased, burned, landmarked,
   completed)? false for a proposal, a permit or plan filing, a pitch, or a
   building designed or under review but not yet built.
4. duplicate_of: the number of an entry under "Already on the page" that reports
   the same event (the same sale, filing, opening, fire) as this story, or null.
   A later, different event at the same building is not a duplicate.
5. building: what the article states plainly about the standing building itself,
   using the article's own spelling. Only fill a field the article states outright
   about THIS building: its name, a former name, its architect, its builder
   (general contractor), its developer (a company or firm), and the year it was
   completed. null for anything not stated, anything about a neighbouring
   building, anything expected or planned, anything from a caption or tag, and
   ALL fields when about_standing_building is false. Never add attribution
   ("according to …") to a value.
"""


def headline_of(f: dict) -> str | None:
    m = LABEL.match((f.get("citation") or {}).get("label") or "")
    return m["headline"] if m else None


def queue_titles() -> dict[str, str]:
    out = {}
    for q in sorted((NEWS / "queue").glob("*.json")):
        try:
            for i in json.loads(q.read_text(encoding="utf-8")).get("items", []):
                out[i["url"]] = i.get("title") or ""
        except (OSError, ValueError):
            continue
    return out


def page_published(url: str) -> str | None:
    """The article's own publication date, from its page's metadata."""
    from read import fetch_landed  # noqa: E402
    try:
        body, _landed = fetch_landed(url, tries=2)
    except Exception:  # noqa: BLE001 — no date is an answer, not a crash
        return None
    page = body.decode("utf-8", "replace")
    for pat in (r'"datePublished"\s*:\s*"(\d{4}-\d{2}-\d{2})',
                r'property="article:published_time"\s+content="(\d{4}-\d{2}-\d{2})',
                r'content="(\d{4}-\d{2}-\d{2})[^"]*"\s+property="article:published_time"',
                r'<time[^>]+datetime="(\d{4}-\d{2}-\d{2})'):
        m = re.search(pat, page)
        if m:
            return m[1]
    return None


def day_stated(text: str, when: str) -> bool:
    """Does the article print this day? "December 4", "Dec. 4", "4 December",
    "12/4" or the ISO date. A weekday alone ("on Thursday") does not count."""
    try:
        d = date.fromisoformat(when)
    except ValueError:
        return False
    month, mon = d.strftime("%B"), d.strftime("%b")
    pats = [rf"\b{month}\.?\s+{d.day}\b", rf"\b{mon}\.?\s+{d.day}\b",
            rf"\b{d.day}\s+{month}\b", rf"\b{d.month}/{d.day}\b", re.escape(when)]
    return any(re.search(p, text, re.I) for p in pats)


def entry_date(f: dict, text: str, published: str | None) -> tuple[str | None, str]:
    """(the entry's date, a note on how it was chosen).

    PIPELINE.md: the event's date where the story gives one, the publication
    date otherwise. A model will fill a day it was never given (a "2025" move
    written as 2025-01-01), so a day other than publication must be printed in
    the article; otherwise the entry takes the publication date."""
    when = (f.get("date") or "").strip()
    precision = f.get("date_precision") or "day"
    if precision == "day" and (when == published or day_stated(text, when)):
        return when, ""
    if published:
        return published, (f" Dated to the article's publication ({published}); "
                           f"the extractor's {when or 'missing date'} is not a day the "
                           "article prints.")
    if precision == "year" and re.match(r"\d{4}", when):
        return when[:4], ""
    if precision == "month" and re.match(r"\d{4}-\d{2}", when):
        return when[:7], ""
    return None, ""


def norm_url(u: str) -> str:
    s = urllib.parse.urlsplit((u or "").strip())
    return f"{s.netloc.removeprefix('www.').lower()}{s.path.rstrip('/')}"


def day_label(d: str) -> str:
    try:
        x = date.fromisoformat(d)
        return f"{x.day} {x.strftime('%B')} {x.year}"
    except ValueError:
        return d


def norm_text(s: str) -> str:
    squash = str.maketrans({"‘": "'", "’": "'", "“": '"',
                            "”": '"', "–": "-", "—": "-", " ": " "})
    return " ".join((s or "").translate(squash).lower().split())


def confirm_headline(headline: str, candidates: list[str]) -> str | None:
    """The outlet's own headline, exactly as it printed it, if ours is it.

    Typography may differ between the <h1>, the share title and the feed (curly
    against straight quotes); the outlet's own string is what gets published."""
    cands = [c for c in candidates if c]
    if headline in cands:
        return headline
    from read import same_text  # noqa: E402
    return next((c for c in cands if same_text(c, headline)), None)


NUMBER_WORDS = dict(zip("1 2 3 4 5 6 7 8 9 10".split(),
                       "one two three four five six seven eight nine ten".split()))


def address_printed(f: dict, text: str) -> bool:
    """Does the article print the street number this finding was resolved on?

    An extractor asked for an address will supply one the story never gave: it
    put Transamerica Pyramid stories on three California Street buildings and
    San Francisco Centre stories on Bush and Post Streets."""
    n = str(f.get("street_number") or "").strip()
    if not n:
        return True
    if re.search(rf"(?<!\d){re.escape(n)}(?!\d)", text):
        return True
    return n in NUMBER_WORDS and bool(re.search(rf"\b{NUMBER_WORDS[n]}\b", text, re.I))


def news_entries(rec: dict) -> list[dict]:
    return [e for e in rec.get("historical_record") or [] if e.get("outlet")]


def judge(f: dict, headline: str, outlet: str, text: str, rec: dict, prior: list[dict],
          args) -> dict:
    from llm import chat_json  # noqa: E402
    lines = [f"[{i}] {e.get('date', '?')} {e['outlet']} — {e.get('headline', '')}"
             for i, e in enumerate(prior)]
    packet = "\n".join([
        f"Page: {rec.get('address')}",
        f"The page's building block today: {json.dumps(rec.get('building') or {}, ensure_ascii=False)}",
        "Already on the page:", *(lines or ["(nothing)"]),
        "",
        f"HEADLINE: {headline}",
        f"Outlet: {outlet}",
        f"Kind of fact (extractor): {f.get('kind')}",
        f"Extractor's note: {f.get('description', '')}",
        f"Extractor's structured facts: {json.dumps(f.get('extra') or {}, ensure_ascii=False)}",
        "",
        "Article text (bounded):",
        text[: args.max_chars] or "(no text retrieved)",
    ])
    out, _stats = chat_json(JUDGE_SYSTEM, packet, JUDGE_SCHEMA, model=args.model,
                            host=args.host, num_ctx=args.num_ctx, timeout=args.timeout)
    return out


def apply_building(rec: dict, found: dict, text: str, sid: str, outlet: str,
                   today: str) -> list[str]:
    """Fill empty `building` fields with what the article plainly states.

    Every value must appear in the article as printed; a field already filled is
    never revised (a disagreement is an `unknowns` sentence); the roll's year is
    never touched, and a completion year that disagrees with it is recorded as
    `completed_conflict`."""
    body = norm_text(text)
    b = dict(rec.get("building") or {})
    filled, unknowns = [], list(rec.get("unknowns") or [])
    for k in BUILDING_FIELDS:
        v = found.get(k)
        if v in (None, ""):
            continue
        if k == "completed":
            if not isinstance(v, int) or not 1800 <= v <= int(today[:4]) \
                    or str(v) not in text:
                continue
        else:
            v = " ".join(str(v).split())
            if len(v) < 2 or norm_text(v) not in body or re.search(
                    r"according to|reported|per |\bsays?\b", v, re.I) \
                    or not stated_in_role(body, v, k):
                continue
        have = b.get(k)
        if have not in (None, ""):
            if norm_text(str(have)) != norm_text(str(v)) and \
                    norm_text(str(v)) not in norm_text(str(have)) and \
                    norm_text(str(have)) not in norm_text(str(v)):
                s = (f"{outlet} gives the building's {FIELD_WORDS[k]} as {v}; "
                     f"the page records {have}.")
                if s not in unknowns:
                    unknowns.append(s)
            continue
        b[k] = v
        filled.append(k)
        if k == "completed":
            roll = (rec.get("parcel") or {}).get("year_built")
            if roll and str(roll) != str(v) and not b.get("completed_conflict"):
                b["completed_conflict"] = (f"The assessor's roll gives {roll}; {outlet} "
                                           f"reports the building completed in {v}.")
    if filled:
        srcs = list(b.get("sources") or [])
        if sid not in srcs:
            srcs.append(sid)
        b["sources"] = srcs
        rec["building"] = b
    if unknowns != list(rec.get("unknowns") or []):
        rec["unknowns"] = unknowns
    return filled


def source_id(rec: dict, fid: str, when: str, url: str) -> tuple[str, bool]:
    """(id, already present). `<feed>-<date>`, `-2` for a second article."""
    base = f"{fid}-{when}"
    have = {s["id"]: s for s in rec.get("sources") or []}
    n = 1
    while True:
        sid = base if n == 1 else f"{base}-{n}"
        if sid not in have:
            return sid, False
        if norm_url(have[sid].get("query", "")) == norm_url(url):
            return sid, True
        n += 1


def publish_one(f: dict, doc: dict, reg: dict, titles: dict, seeded: dict,
                accepted: dict, args, today: str) -> tuple[str, str]:
    """(status, note) for one pending finding; writes the page when it publishes."""
    from read import article_text, feed_for  # noqa: E402
    res = f.get("resolution") or {}
    if res.get("status") != "resolved":
        return "pending", ("The resolver did not place this address: "
                           + (res.get("note") or res.get("status") or "no resolution"))
    path = res["path"]
    rec = load_page(path)
    if rec is None:
        why = seeded["refused"].get(res.get("apn"))
        return "pending", (f"No page at {path}; the seeder refused the parcel: {why}"
                           if why else f"No page at {path} yet, and no manifest seeded one.")
    url = (f.get("citation") or {}).get("url") or ""
    for e in news_entries(rec):
        if norm_url(e.get("url", "")) == norm_url(url):
            return "declined", (f"Duplicate: {path} already carries this article "
                                f"({e.get('date')} {e['outlet']} — {e.get('headline')}).")
    headline = headline_of(f)
    if not headline:
        return "pending", "citation.label is not in the `Outlet, “Headline,” date` shape."
    # The feed may live on another host than the articles (the Chronicle is read
    # through Bluesky), so the items file's own feed counts when its outlet is
    # the one the label already names.
    fid = feed_for(url)
    m = LABEL.match(f["citation"].get("label") or "")
    own = doc.get("source_id")
    if (not fid or fid not in reg) and own in reg and m and m["outlet"] == reg[own]["outlet"]:
        fid = own
    if not fid or fid not in reg:
        return "pending", (f"The article's site ({urllib.parse.urlsplit(url).netloc}) is "
                           "not a registered feed, so there is no outlet name to credit.")
    outlet = reg[fid]["outlet"]
    text, how, h1, canonical, shared = article_text(url, fid)
    if text and not address_printed(f, text):
        return "pending", (f"The article does not print {f.get('address_as_written')}; the "
                           "address is the extractor's. A person has to confirm which "
                           "building the story is about.")
    when, date_note = entry_date(f, text, page_published(url))
    if not when or when > today:
        return "pending", (f"No usable date: the extractor gave {f.get('date') or 'none'} "
                           f"({f.get('date_precision')}) and the article's publication "
                           "date could not be read.")
    exact = confirm_headline(headline, [h1, shared, titles.get(url, "")])
    if not exact:
        return "pending", (f"The headline “{headline}” matches neither the article's "
                           f"own <h1> ({h1 or 'unread'}) nor its feed title; it is "
                           "published verbatim or not at all.")
    prior = news_entries(rec) + accepted.get(path, [])
    try:
        verdict = judge(f, exact, outlet, text, rec, prior, args)
    except RuntimeError as exc:
        return "pending", f"The local model could not judge the story: {exc}"
    if verdict.get("headline_names_private_individual"):
        who = ", ".join(f"{p['name']} ({p['role']})"
                        for p in verdict.get("people_in_headline") or [])
        return "declined", ("The headline names a private individual"
                            + (f": {who}" if who else "") + ".")
    if verdict.get("relays_another_outlet"):
        orig = verdict.get("original_outlet") or "another outlet"
        return "pending", (f"{outlet} is relaying {orig}'s report. Cite the reporting, "
                           "not the relay: the entry should be the original's headline, "
                           "outlet and date, which needs the original article.")
    dup = verdict.get("duplicate_of")
    if isinstance(dup, int) and 0 <= dup < len(prior):
        e = prior[dup]
        return "declined", (f"One event, one entry: {path} already carries it as "
                            f"{e.get('date')} {e['outlet']} — “{e.get('headline')}”.")

    sid, present = source_id(rec, fid, when, url)
    entry = {"date": when, "kind": (f.get("kind") or "news").replace("_", " "),
             "headline": exact, "outlet": outlet, "url": url, "source": sid}
    rec.setdefault("historical_record", []).append(entry)
    if not present:
        rec.setdefault("sources", []).append({
            "id": sid, "name": f"{outlet}, “{exact},” {day_label(when)}",
            "query": url, "retrieved": today})
    filled = []
    if verdict.get("about_standing_building") and not PROPOSAL.search(f.get("kind") or ""):
        filled = apply_building(rec, verdict.get("building") or {}, text, sid, outlet, today)
    save_page(path, rec)
    accepted.setdefault(path, []).append(entry)
    note = f"Published on {path} as {sid}."
    if res.get("apn") in seeded["created"]:
        note += (f" The parcel was seeded from research/manifests/news-{args.batch}.json "
                 "in the same PR.")
    note += date_note
    if filled:
        note += f" Building fields from the article: {', '.join(filled)}."
    return "published", note


def cmd_publish(b: Batch, args, today: str) -> dict:
    from llm import reachable  # noqa: E402
    why = reachable(args.host, args.model)
    if why:
        raise SystemExit(f"publish: {why} — nothing written; every finding stays pending.")
    reg = feeds()
    titles = queue_titles()
    sp = seed_state_path(args.batch) if args.batch else None
    seeded = (json.loads(sp.read_text(encoding="utf-8")) if sp and sp.exists()
              else {"created": [], "refused": {}})
    accepted: dict[str, list] = {}
    tally = {"published": 0, "declined": 0, "pending": 0}
    todo = [(p, d, f) for p, d, f in b.findings() if retryable(f)]
    held = sum(1 for _p, _d, f in b.findings() if pending(f) and not retryable(f))
    if held:
        log(f"publish: leaving {held} pending finding(s) whose note is a judgement, "
            "not a blocker this script can re-check")
    todo.sort(key=lambda t: t[2].get("date") or "")       # older first: it is the original
    for p, doc, f in todo:
        status, note = publish_one(f, doc, reg, titles, seeded, accepted, args, today)
        set_publish(f, status, note)
        b.touch(p)
        b.save()                                           # one finding, one write
        tally[status] += 1
        log(f"publish: {status:<9} {f['id']}  {f['address_as_written']}  — {note}")
    log("publish: " + ", ".join(f"{n} {s}" for s, n in tally.items()))
    return tally


# --------------------------------------------------------------------------- #
# Stage 5c: the homepage's In the news grid
# --------------------------------------------------------------------------- #

def card_html(rec: dict, path: str, entry: dict) -> str:
    """One card, in the exact shape news/PIPELINE.md → The homepage grid gives."""
    import seed_pages as sp  # noqa: E402
    lat, lng = rec["coordinates"]["lat"], rec["coordinates"]["lng"]
    label = rec["address"].split(",")[0]
    rec = {**rec, "path": rec.get("path") or path}
    if sp.page_photo(rec):
        media = sp.facade_media(rec, label, "media", " " * 10, caption=False)
    else:
        media = (f'          <ktp-streetview location="{lat},{lng}" label="{sp.esca(label)}">\n'
                 '            <figure class="media">\n'
                 '              <div class="media-empty">\n'
                 '                <span class="ic ic-pin"></span>\n'
                 f'                <span>{lat:.4f}, {"−" if lng < 0 else ""}{abs(lng):.4f}</span>\n'
                 '              </div>\n'
                 '            </figure>\n'
                 '          </ktp-streetview>')
    return ("\n"
            f'        <a href="{path}">\n'
            f'{media}\n'
            f'          <span class="card-label">{sp.esc(label)}</span>\n'
            '        </a>\n'
            f'        <p class="card-news"><em>{sp.esc(entry["headline"])}</em>'
            f'<a class="card-outlet" href="{sp.esca(entry["url"])}">{sp.esc(entry["outlet"])}'
            '<span class="card-ext">&nbsp;<span class="ic ic-link" aria-hidden="true">'
            '</span></span></a></p>')


def cmd_grid(b: Batch) -> list[str]:
    """Twelve cards, newest first by the entry's date, one per page.

    Candidates are the cards already there (dated from their page's entry) and
    every entry this run published. A card kept is kept byte for byte; a page
    with a newer story gets its card replaced, never a second one."""
    import seed_pages as sp  # noqa: E402
    page = HOMEPAGE.read_text(encoding="utf-8")
    grid = sp.HOME_NEWS_GRID.search(page)
    if not grid:
        raise SystemExit("grid: the homepage has no news grid to update")
    cands = []                              # (date, is_new, order, path, html)
    on_grid: set = set()
    for i, li in enumerate(sp.homepage_news_cards(page)):
        path = re.search(r'<a href="(/[^"]*)">', li)[1]
        url = html.unescape(re.search(r'<a class="card-outlet" href="([^"]+)"', li)[1])
        rec = load_page(path) or {}
        e = next((e for e in news_entries(rec) if norm_url(e.get("url", "")) == norm_url(url)),
                 None)
        if not e:
            log(f"grid: dropping the card for {path} — its page no longer carries {url}")
            continue
        cands.append((e["date"], 0, i, path, li))
        on_grid.add((path, norm_url(url)))
    for _p, _d, f in b.findings():
        if (f.get("publish") or {}).get("status") != "published":
            continue
        path = f["resolution"]["path"]
        rec = load_page(path)
        url = f["citation"]["url"]
        e = next((e for e in news_entries(rec or {})
                  if norm_url(e.get("url", "")) == norm_url(url)), None)
        if not rec or not e or (path, norm_url(url)) in on_grid:
            continue
        cands.append((e["date"], 1, 0, path, card_html(rec, path, e)))
    best: dict[str, tuple] = {}
    for c in cands:                         # one card per page: its newest story
        if c[3] not in best or (c[0], c[1]) > (best[c[3]][0], best[c[3]][1]):
            best[c[3]] = c
    keep = sorted(best.values(), key=lambda c: (c[0], c[1], -c[2]), reverse=True)[:GRID_SIZE]
    inner = "\n" + "\n".join(f"      <li>{c[4]}</li>" for c in keep) + "\n    "
    if inner != grid[1]:
        HOMEPAGE.write_text(page[:grid.start(1)] + inner + page[grid.end(1):],
                            encoding="utf-8")
        log(f"grid: {sum(1 for c in keep if c[1])} new card(s); "
            f"{len(keep)} on the homepage")
    else:
        log("grid: unchanged (nothing published is newer than the twelve)")
    return [c[3] for c in keep if c[1]]


# --------------------------------------------------------------------------- #

def main() -> int:
    from llm import DEFAULT_HOST, DEFAULT_MODEL  # noqa: E402
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=("resolve", "manifest", "seed", "publish",
                                        "grid", "all"))
    ap.add_argument("batch", nargs="?", help="items batch, e.g. 2026-12-11")
    ap.add_argument("--all-pending", action="store_true",
                    help="also every pending finding anywhere under news/items/")
    ap.add_argument("--on", default=date.today().isoformat(), help="today, YYYY-MM-DD")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--host", default=DEFAULT_HOST)
    ap.add_argument("--num-ctx", type=int, default=12288)
    ap.add_argument("--max-chars", type=int, default=9000)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    if args.command != "grid" and not args.batch:
        ap.error(f"{args.command} needs a batch")
    b = Batch(args.batch, args.all_pending)
    if args.command in ("resolve", "all"):
        cmd_resolve(b, args.on)
    if args.command in ("manifest", "all"):
        cmd_manifest(b)
    if args.command in ("seed", "all"):
        cmd_seed(b, args.on)
    if args.command in ("publish", "all"):
        cmd_publish(b, args, args.on)
    if args.command in ("grid", "all"):
        if args.command == "grid" and not args.batch:
            b = Batch(None, False)
        cmd_grid(b)
    return 0


if __name__ == "__main__":
    sys.exit(main())
