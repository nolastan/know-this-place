#!/usr/bin/env python3
"""Fold a building's trade contracts into one page entry. usage: fold.py FINDINGS

Where a page gets a whole-building contract from this batch, every other
contract for that page (plumbing, painting, brick work ...) is written into
the main entry as one sentence, with its own source, instead of an entry of
its own. On a page with no such contract the largest carries the rest."""
import json, re, sys
from collections import defaultdict
FP = sys.argv[1]
d = json.load(open(FP))
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
WHOLE = re.compile(r"^(all work|most of the work|(an? )?(one|two|three|four|five|six|seven|eight)[- ]storey|an? (cottage|building|residence|dwelling|store))", re.I)
def human(iso):
    y, m, dd = iso.split("-")
    return f"{int(dd)} {MONTHS[int(m) - 1]} {y}"
def trade(f):
    w = re.sub(r"^(A building contract was recorded|Building work was reported) for ", "", f["description"]).split(", at $")[0].split(". ")[0].rstrip(".")
    w = re.sub(r",? (for|on) (a|an|the) [^,;]*?(building|cottage|residence|flats)( with a basement)?$", "", w)
    con = f["extra"].get("contractor")
    bits = [x for x in (con, f"${f['extra']['cost_usd']:,}" if f["extra"].get("cost_usd") else None, human(f["date"])) if x]
    return f"{w} ({', '.join(bits)})"
pages = defaultdict(list)
# idempotent: a re-run after hand declines starts from no folds, or an entry keeps the
# date of a main contract that has since been declined
for f in d["findings"]:
    if not (f.get("publish") or {}).get("status"):
        f["extra"].pop("_group_date", None)
        f["extra"].pop("_merged", None)
for f in d["findings"]:
    r = f["resolution"]
    if r["status"] == "resolved" and r.get("path") and not (f.get("publish") or {}).get("status") and not f["extra"].get("_credit_only"):
        pages[r["path"]].append(f)
n = 0
for path, fs in pages.items():
    if len(fs) < 2:
        continue
    body = lambda f: re.sub(r"^A building contract was recorded for ", "", f["description"])
    mains = [f for f in fs if f["kind"] == "building contract" and WHOLE.match(body(f))]
    # no contract for the whole building: the largest one carries the others
    main = max(mains or fs, key=lambda f: f["extra"].get("cost_usd") or 0)
    rest = sorted([f for f in fs if f is not main], key=lambda f: f["date"])
    for f in rest:
        f["extra"]["_group_date"] = main["date"]
    main["extra"]["_merged"] = main["description"] + " Further contracts for the building: " + "; ".join(trade(f) for f in rest) + "."
    main["extra"]["_group_date"] = main["date"]
    n += 1
json.dump(d, open(FP, "w"), indent=1, ensure_ascii=False)
print(n, "pages folded")
