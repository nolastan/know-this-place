#!/usr/bin/env python3
"""Turn a hand transcription of Spring Valley tap-record leaves into a findings file.

    python3 research/tools/spring-valley-taps/build.py <transcription.tsv>... --batch <name>

The transcription is read by eye from the leaf images (hdr.py finds a street's
leaves, cols.py crops the date and street-number columns side by side). One row
per tap: vol, leaf, street (EAS name), date (ISO, to the day or month),
number as written today (the upper number where an old one is struck through
beneath it), the struck old number, the reader's confidence, a note.
Applicants' names are never transcribed: they are owners and builders, and the
privacy limits keep them off a page (research/AGENTS.md).
"""
import json, re, sys
from pathlib import Path

VOLS = {
    "springvalleywate01unse": "vol. 1 (Abbey Street to Custer Street)",
    "springvalleywate02unse": "vol. 2 (Daisy Street to Fulton Street)",
    "springvalleywate03unse": "vol. 3 (Galvez Street to Kramer Place)",
    "taprecords04spri": "vol. 4 (Lafayette Place to Oxford Street)",
    "taprecords05spri": "vol. 5 (P Street to Ryan Street)",
}
SHORT = {"springvalleywate01unse": "v1", "springvalleywate02unse": "v2",
         "springvalleywate03unse": "v3", "taprecords04spri": "v4", "taprecords05spri": "v5"}

def expand(num):
    """'126-32' -> ('126', '126-132'); '1191-3' -> ('1191', '1191-1193'); '65A' -> ('65', None)."""
    s = num.replace("½", "").strip()
    m = re.fullmatch(r"(\d+)[A-Za-z]?-(\d+)[A-Za-z]?", s)
    if m:
        a, b = m.groups()
        if len(b) < len(a):
            b = a[: len(a) - len(b)] + b
        return a, f"{a}-{b}"
    m = re.fullmatch(r"(\d+)[A-Za-z]?", s)
    return (m.group(1), None) if m else (None, None)

def main():
    args = sys.argv[1:]
    batch = args[args.index("--batch") + 1]
    files = [a for a in args if a.endswith(".tsv")]
    out = Path("research/findings/spring-valley-taps") / f"{batch}.json"
    prev = {}
    if out.exists():  # keep resolution/publish decisions already written
        for f in json.loads(out.read_text())["findings"]:
            prev[f["id"]] = f
    findings, leaves = [], set()
    n = 0
    for tsv in files:
        for line in Path(tsv).read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            vol, leaf, street, date, num, old, conf, note = (line.split("\t") + [""] * 8)[:8]
            leaves.add((vol, leaf))
            n += 1
            fid = f"{batch}-{n:04d}"
            base, rng = expand(num)
            street_title = street.title()
            ent = {
                "id": fid,
                "date": date,
                "date_precision": "day" if len(date) == 10 else "month",
                "kind": "water connection",
                "address_as_written": f"{num} {street_title} Street" + (f" (struck through: {old})" if old else ""),
                "street_number": base or num,
                "street_name": street,
                "street_type": "ST",
                "description": "The Spring Valley Water Company recorded a new water service connection (a tap) at this number.",
                "extra": {k: v for k, v in {
                    "address_range_as_recorded": rng,
                    "former_number_as_recorded": old or None,
                    "reading_note": note or None,
                }.items() if v},
                "citation": {
                    "label": f"Spring Valley Water Company, Tap Records, {VOLS[vol]}, {street_title} Street, leaf n{leaf}",
                    "url": f"https://archive.org/details/{vol}/page/n{leaf}/mode/1up",
                    "locator": f"leaf n{leaf}, Date and Street No. columns",
                },
                "raw": {"text": f"{date} | No. {num}" + (f" over struck {old}" if old else ""),
                        "note": "Transcribed by eye from the handwritten leaf; the applicant's name column is not transcribed."},
                "confidence": conf,
                "resolution": {"status": "unresolved", "method": "Not yet resolved.", "checked_on": "2026-12-29"},
            }
            if conf == "low":
                ent["resolution"] = {"status": "unresolved", "checked_on": "2026-12-29",
                                     "method": "Reading uncertain: a digit of the number or the year is not legible enough to place."}
            if fid in prev and prev[fid].get("address_as_written") == ent["address_as_written"]:
                for k in ("resolution", "publish", "conflict", "note"):
                    if k in prev[fid]:
                        ent[k] = prev[fid][k]
            findings.append(ent)
    doc = {
        "source_id": "spring-valley-taps",
        "batch": batch,
        "read_on": "2026-12-29",
        "notes": "Hand transcription of the leaves listed in coverage; dates and street numbers only.",
        "coverage": {
            "unit": "ledger leaves",
            "examined": len(leaves),
            "mentions": n,
            "remaining": "",
            "note": "",
        },
        "findings": findings,
    }
    if out.exists():
        old = json.loads(out.read_text())
        doc["coverage"]["remaining"] = old["coverage"].get("remaining", "")
        doc["coverage"]["note"] = old["coverage"].get("note", "")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    print(out, n, "entries", len(leaves), "leaves")

if __name__ == "__main__":
    main()
