#!/usr/bin/env python3
"""Record decisions on the sf-housing-inventory findings and publish the rest.

    python3 research/tools/sf-housing-inventory/publish.py <pr-number>

DECLINE: repeats of a completion the page already dates (mostly the MOHCD
portfolio), and placements whose parcel the roll dates to another building.
A resolved finding whose page does not exist is held (research/AGENTS.md,
Facts held for a page). Everything else is appended to the page's
historical_record with a per-report source id.
"""
import glob, json, os, sys
sys.path.insert(0, "research/tools"); import pagejson

PR = sys.argv[1]
TODAY = "2026-12-27"
REPEAT = "Declined: the page already dates the building's completion from another source"
DECLINE = {
 "vol-1981-1987-0005": "Declined: adds only a unit count to the build year the page already shows.",
 "vol-1981-1987-0006": "Declined: adds only a unit count to the build year the page already shows.",
 "vol-1981-1987-0025": "Declined: adds only a unit count to the build year the page already shows.",
 "vol-1981-1987-0015": REPEAT + " (sf-mohcd-affordable-portfolio, December 1985).",
 "vol-1981-1987-0021": REPEAT + " (corbett-heights-neighbors: thirteen condominiums, 1985).",
 "vol-1981-1987-0022": REPEAT + " (sf-mohcd-affordable-portfolio: Dunleavy Plaza, 50 homes, November 1986; this report gives 28 units in 1985, a disagreement not adjudicated here).",
 "vol-1981-1987-0024": REPEAT + " (Dorothy Day Community, 1986).",
 "vol-1981-1987-0030": "Declined: the roll dates the building on this parcel to 1911 (the page is the Harrison auto showroom); the 1987 condominium project at the corner is another building.",
 "vol-1981-1987-0032": REPEAT + " (sf-tall-building-inventory, 1986).",
 "vol-1988-1991-0007": REPEAT + " (sf-mohcd-affordable-portfolio, August 1991).",
 "vol-1988-1991-0011": "Declined: the page's parcel carries a 19-unit rehabilitation in 1990 (sf-mohcd-affordable-portfolio); whether the 165-unit Geary Courtyard is this building is not settled by either record.",
 "vol-1988-1991-0013": REPEAT + " (sf-mohcd-affordable-portfolio: Lady Shaw, February 1991).",
 "vol-1992-1996-0005": REPEAT + " (Lombard Plaza senior housing opened April 1992).",
 "vol-1992-1996-0012": REPEAT + " (Tenderloin Family Housing, grand opening February 1994).",
 "vol-1992-1996-0017": REPEAT + " (sf-mohcd-affordable-portfolio: Plaza del Sol, August 1995).",
 "vol-1992-1996-0022": REPEAT + " (sf-mohcd-affordable-portfolio, September 1993).",
 "vol-1992-1996-0023": REPEAT + " (sf-mohcd-affordable-portfolio: Del Carlo Court, December 1993).",
 "vol-1992-1996-0024": REPEAT + " (sf-mohcd-affordable-portfolio: Padre Palou Community, July 1992).",
 "vol-1997-2000-0025": "Declined: the parcel the address joins today carries a building the roll dates to 2020.",
 "vol-1997-2000-0027": REPEAT + " (sf-mohcd-affordable-portfolio, October 1997).",
 "vol-1997-2000-0031": "Declined: the address joins 585 Natoma, whose building the roll dates to 1977; not the 1996 building.",
 "vol-1997-2000-0032": REPEAT + " (sf-mohcd-affordable-portfolio, April 1997).",
 "vol-1997-2000-0034": REPEAT + " (sf-mohcd-affordable-portfolio, June 1995).",
 "vol-1997-2000-0036": REPEAT + " (sf-mohcd-affordable-portfolio: Columbia Park, March 1996).",
 "vol-1997-2000-0057": REPEAT + " (sf-mohcd-affordable-portfolio: Alcantara Court, June 1998).",
 "vol-1997-2000-0059": REPEAT + " (sf-mohcd-affordable-portfolio, June 1998).",
}
REWORD = {
 "vol-1997-2000-0058": "Opened in 1998 as Juan Pifarre, 30 affordable family apartments developed by the Mission Housing Development Corporation.",
}

def report_of(f):
    return f["citation"]["locator"].split(" report")[0]

pages = {}
for path in sorted(glob.glob("research/findings/sf-housing-inventory/*.json")):
    doc = json.load(open(path))
    for f in doc["findings"]:
        r = f["resolution"]
        if r["status"] != "resolved":
            continue
        if f["id"] in REWORD:
            f["description"] = REWORD[f["id"]]
        page = r["path"].strip("/") + "/data.json"
        if f["id"] in DECLINE:
            f["publish"] = {"status": "declined", "note": DECLINE[f["id"]]}
        elif not os.path.exists(page):
            f["resolution"] = {"status": "unresolved",
                "note": f"Placed on parcel {r['apn']} ({r.get('eas_address')}), which has no page; held until another fact gives the parcel a page. {r['method']}",
                "checked_on": TODAY}
            f.setdefault("extra", {})["placed_apn"] = r["apn"]
            f.pop("publish", None)
        else:
            f["publish"] = {"status": "published", "pr": f"#{PR}"}
            pages.setdefault(page, []).append(f)
    json.dump(doc, open(path, "w"), indent=1, ensure_ascii=False); open(path, "a").write("\n")

for page, fs in pages.items():
    data, fmt = pagejson.load(page)
    hr = data.setdefault("historical_record", [])
    srcs = data.setdefault("sources", [])
    for f in fs:
        rep = report_of(f)
        sid = f"sf-housing-inventory-{rep}"
        if not any(e.get("description") == f["description"] for e in hr):
            hr.append({"date": f["date"], "kind": "construction", "description": f["description"], "source": sid})
        if not any(s.get("id") == sid for s in srcs):
            srcs.append({"id": sid, "name": f["citation"]["label"], "label": f"Housing Inventory {rep}, SF Planning",
                         "url": f["citation"]["url"], "retrieved": TODAY})
    pagejson.save(page, data, fmt)
print(len(pages), "pages;", sum(len(v) for v in pages.values()), "entries")
for p in pages: print(os.path.dirname(p))
