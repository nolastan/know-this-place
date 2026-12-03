#!/usr/bin/env python3
"""Hand decisions, held facts, credits and same-day merges. usage: final.py FINDINGS [UNRESOLVE_JSON]"""
import json, re, sys
FP = sys.argv[1]
d = json.load(open(FP))
# item (or "leaf:item") -> note, for placements a reader refuses by hand (RUN_DIR/unresolve.json, optional)
import os
UNRES = json.load(open(sys.argv[2])) if len(sys.argv) > 2 and os.path.exists(sys.argv[2]) else {}
WHOLE = re.compile(r"^(all work|most of the work|erect|(one|two|three|four|five|six|seven|eight|1 1/2|1½|\d)[- ](and one-half[- ])?stor)", re.I)
TRADE = re.compile(r"^(plumbing|painting|steam|electric|marble|tile|lathing|plaster|brick work|tinning|ornamental|leaded|carpenter|mill|excavat|cement|steel|sewer|heating|grading|elevator|one electric|glass|roofing)", re.I)
for f in d["findings"]:
    x, r = f["extra"], f["resolution"]
    it = x["item"]
    leaf = f["citation"]["locator"].split("-n")[1].split(" ")[0]
    if f"{leaf}:{it}" in UNRES:
        it = f"{leaf}:{it}"
    if it in UNRES and r["status"] == "resolved":
        f["resolution"] = {"status": "unresolved", "checked_on": r["checked_on"], "note": UNRES[it], "by_hand": True}
        x.pop("_held", None)
        continue
    if r["status"] != "resolved":
        continue
    if x.get("_held"):
        apn = r["apn"]
        why = ("the kind of work was not put into words" if x.get("_nowords") else
               "a plain house with no architect named, or a small job, on a parcel with no page yet")
        f["resolution"] = {"status": "unresolved", "checked_on": r["checked_on"],
                           "note": f"Placed on parcel {apn} and read from the page image, but not published: {why}, held until another fact gives this parcel a page (research/AGENTS.md, Facts held for a page). {r['method']}"}
        x["placed_apn"] = apn
        continue
    work = (f["raw"]["text"].split(") ", 1)[1].split(". ")[0])
    sub = bool(TRADE.match(work))
    if f["kind"] == "building contract" and not sub:
        x["_credit"] = True
        # Only a contract for the whole building names its builder; a trade
        # (wrecking, glazing, sheet metal ...) that TRADE misses must not.
        if x.get("contractor") and WHOLE.match(work):
            x["_builder"] = True
    elif f["kind"] == "building contract" and x.get("architect"):
        x["_credit"] = True
json.dump(d, open(FP, "w"), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(f["resolution"]["status"] + ("/held" if f["extra"].get("placed_apn") else "") for f in d["findings"]))
