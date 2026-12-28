"""Kept as the record of the 1941 batch's hand decisions (it ran before run.py existed; later editions put theirs in decisions/<batch>.json).

Publish decisions for valuation-1941, made by hand after reading each target page.

DESC: final wording (and kind) for every finding published. Anything resolved
and not in DESC is declined: either the page already dates the same work
within a year (DUP from the classify pass), or listed in UNPLACE / ALREADY.
"""
import json, sys
P = sys.argv[1]
SH, C, A = "site history", "construction", "alteration"
DESC = {
 "0004": (SH, "The Sara B. Cooper School building that stood here in 1941 had been put up in 1915."),
 "0010": (A, "The Hancock School building here was reconstructed in 1934–35."),
 "0011": (SH, "A school building put up in 1918 stood here in 1941."),
 "0014": (C, "Another building or wing of the Washington Irving School here was put up in 1924."),
 "0015": (A, "The Washington Irving School building here was reconstructed in 1934–35."),
 "0021": (C, "Another building or wing of the Spring Valley School here was put up in 1923."),
 "0023": (A, "The Spring Valley School building here was reconstructed in 1934–35."),
 "0025": (C, "The Commodore Stockton School annex here was put up in 1924."),
 "0052": (C, "Another building or wing of the Sherman School here was put up in 1939."),
 "0060": (C, "The Girls High School building here was completed in 1913."),
 "0082": (A, "The Alta Vista School building here was reconstructed in 1934–35."),
 "0084": (C, "Another building or wing of the John Muir School here was put up in 1938."),
 "0086": (SH, "The Hearst School building that stood here in 1941 had been put up in 1888."),
 "0091": (SH, "The Madison School building that stood here in 1941 had been put up in 1910."),
 "0092": (SH, "Another building or wing of the Madison School that stood here in 1941 had been put up in 1927."),
 "0104": (C, "The Andrew Jackson School building here was put up in 1924."),
 "0144": (SH, "An earlier firehouse for Engine Company No. 45, built in 1910, stood here in 1941."),
 "0146": (C, "Another building or wing of the Columbus School here was put up in 1923."),
 "0147": (A, "The Columbus School building here was reconstructed in 1934–35."),
 "0157": (C, "Another building or wing of the McKinley School here was put up in 1922."),
 "0158": (C, "The Fire Department's Ashbury Tank, a reservoir of the high-pressure fire system, was built here in 1912."),
 "0182": (C, "Another building of the Board of Education's Harrison Street warehouse here was put up in 1928."),
 "0186": (SH, "A Continuation School building put up in 1909 stood here in 1941."),
 "0196": (C, "Another building or wing of the Edison School here was put up in 1939."),
 "0200": (C, "The Horace Mann Junior High School building here was put up in 1924."),
 "0205": (SH, "The Lincoln School building that stood here in 1941 had been put up in 1911."),
 "0214": (SH, "A Buena Vista School building put up in 1880 stood here in 1941; the Samuel Gompers Trades School was then using it."),
 "0238": (C, "The Bay View Police Station building here was put up in 1912."),
 "0258": (C, "The Excelsior School building here was put up in 1911."),
 "0259": (C, "Another building or wing of the Excelsior School here was put up in 1920."),
 "0260": (A, "The Excelsior School building here was reconstructed in 1934–35."),
 "0262": (C, "The firehouse here, for Engine Company No. 43, was built in 1911."),
 "0276": (SH, "An earlier Glen Park School building, put up in 1908, still stood here in 1941."),
}
CONFLICT = {
 "0262": "The firehouse is dated both 1911 and 1930.",
 "0276": "The first Glen Park School is dated both 1908 and 1910–12.",
 "0238": "The police station is dated both 1911 and 1912.",
}
UNPLACE = {
 "0203": "Lot area matches 642 Howard Street (block 3722) to 1 sq ft, but that page records a one-storey store building put up in 1923 on its parcel, not a firehouse of 1917; not placed.",
 "0210": "The date is a handwritten correction (typed 1906, struck out, 1939 written in) and the placement on 525 Brannan Street rests on lot area alone; not placed.",
 "0241": "Lot area matches 4700 3rd Street (block 5311) within 0.3%, but that page records an Italianate commercial block of about 1885 on its parcel, not a firehouse; not placed.",
}
ALREADY = {"0129": "The page already dates the firehouse to 1905.", "0172": "The page already dates the firehouse to 1923."}
d = json.load(open(P))
for f in d["findings"]:
    k = f["id"][-4:]; tag = f.pop("_tag", None); dup = f.pop("_dup", None)
    if k in UNPLACE:
        f["resolution"] = {"status": "unresolved", "checked_on": "2026-12-24", "note": UNPLACE[k]}
        continue
    if f["resolution"]["status"] != "resolved": continue
    if k in DESC:
        f["kind"], f["description"] = DESC[k]
        if k in CONFLICT: f["conflict"] = CONFLICT[k]
        f["publish"] = {"status": "published", "pr": "PRNUM"}
    elif k in ALREADY:
        f["publish"] = {"status": "declined", "note": ALREADY[k]}
    else:
        assert tag == "DUP", (k, tag, f["description"])
        f["publish"] = {"status": "declined", "note": f"The page already dates this work within a year ({dup[0][0]})."}
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
print(sum(1 for f in d["findings"] if f.get("publish", {}).get("status") == "published"), "to publish")
