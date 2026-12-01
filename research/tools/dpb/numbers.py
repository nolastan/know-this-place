#!/usr/bin/env python3
"""Look printed street numbers up in EAS and the roll. usage: numbers.py RUN_DIR"""
import json, sys, glob, os
sys.path.insert(0, "research/tools")
import resolve_eas as r

RUN = sys.argv[1]
rows = json.load(open(f"{RUN}/rows.json"))
pages = {}
for p in glob.glob("san-francisco/*/*/*/data.json"):
    try:
        a = json.load(open(p)).get("apn")
    except Exception:
        continue
    pages.setdefault(a, []).append(os.path.dirname(p))
out = {}
for it, d in rows.items():
    p = d["parse"]
    if p.get("mode") != "number":
        continue
    name, stype = p["street"][0], p["street"][1]
    q = {"street_name": name, "address_number": p["number"]}
    if stype:
        q["street_type"] = stype
    res = r.api_get(r.EAS, {**q, "$select": "address,parcel_number", "$limit": 20})
    apns = sorted({x["parcel_number"] for x in res if x.get("parcel_number")})
    if len(apns) != 1:
        out[it] = {"apn": None, "n": len(apns)}
        continue
    roll = r.api_get(r.ROLL, {"parcel_number": apns[0], "$order": "closed_roll_year DESC", "$limit": 1})
    y = roll[0].get("year_property_built") if roll else None
    st = roll[0].get("number_of_stories") if roll else None
    out[it] = {"apn": apns[0], "year": y, "stories": st, "addresses": [x["address"] for x in res],
               "pages": pages.get(apns[0], [])}
json.dump(out, open(f"{RUN}/numbers.json", "w"), indent=1)
print(json.dumps(out, indent=0)[:2000])
