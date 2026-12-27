"""Write the published valuation-1941 findings onto their pages (insert by date, never re-sort)."""
import json, re, sys
sys.path.insert(0, "research/tools")
import pagejson
P = sys.argv[1]
SID = "sf-city-property-valuations-1941"
SRC = {"id": SID,
       "name": "Valuation of Real Property Owned by the City and County of San Francisco, June 30, 1941 (Real Estate Department)",
       "label": "Real Estate Department, City and County of San Francisco, San Francisco Public Library (Internet Archive)",
       "query": "https://archive.org/details/valuationofrealp1940sanf",
       "retrieved": "2026-12-24"}
def year(s):
    m = re.search(r"\d{4}", str(s)); return int(m.group()) if m else None
d = json.load(open(P)); touched = []
for f in d["findings"]:
    if f.get("publish", {}).get("status") != "published": continue
    path = f["resolution"]["path"].strip("/") + "/data.json"
    page, fmt = pagejson.load(path)
    hr = page.setdefault("historical_record", [])
    entry = {"date": f["date"], "kind": f["kind"], "description": f["description"], "source": SID}
    if any(e.get("description") == entry["description"] for e in hr): continue
    y = year(f["date"]); pos = len(hr)
    for i, e in enumerate(hr):
        ey = year(e.get("date"))
        if ey and ey > y: pos = i; break
    hr.insert(pos, entry)
    if not any(s.get("id") == SID for s in page.get("sources", [])):
        page.setdefault("sources", []).append(SRC)
    if f.get("conflict"):
        u = page.setdefault("unknowns", [])
        if f["conflict"] not in u: u.append(f["conflict"])
    pagejson.save(path, page, fmt); touched.append(path.rsplit("/", 1)[0])
print("\n".join(sorted(set(touched))))
