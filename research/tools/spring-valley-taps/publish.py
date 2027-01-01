#!/usr/bin/env python3
"""Put a placed tap-record batch on its pages, and mark the findings.

    python3 research/tools/spring-valley-taps/publish.py research/findings/spring-valley-taps/<batch>.json --pr N

One timeline entry per page and date (two taps the same day on one parcel are
one event), its source, and the finding's conflict, if any, as an `unknowns`
line. Idempotent: an entry whose source id is already on the page is skipped.
Prints the pages it touched, for `seed_pages.py render`.
"""
import json, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import pagejson

MONTHS = "January February March April May June July August September October November December".split()

def fmt_date(d):  # for a label; unused by the entry text
    y, m = int(d[:4]), int(d[5:7])
    return f"{int(d[8:10])} {MONTHS[m-1]} {y}" if len(d) == 10 else f"{MONTHS[m-1]} {y}"

def nums(f):
    rng = (f.get("extra") or {}).get("address_range_as_recorded")
    if rng:
        a, b = rng.split("-")
        return f"{a}–{b}"
    return f["street_number"]

def main():
    path = Path(sys.argv[1]); pr = sys.argv[sys.argv.index("--pr") + 1]
    data = json.loads(path.read_text())
    groups = defaultdict(list)
    for f in data["findings"]:
        if f["resolution"]["status"] == "resolved" and f.get("publish", {}).get("status") != "published":
            groups[(f["resolution"]["path"], f["date"])].append(f)
    touched = []
    for (page, date), fs in sorted(groups.items()):
        p = Path(page.strip("/")) / "data.json"
        d, fmt = pagejson.load(p)
        f0 = fs[0]
        vol = f0["citation"]["url"].split("/details/")[1].split("/")[0]
        leaf = f0["citation"]["locator"].split()[1].rstrip(",")
        sid = f"spring-valley-taps-{vol}-{leaf}"
        street = f0["street_name"].title() + " Street"
        hr = d.setdefault("historical_record", [])
        if not any((e.get("source") == sid and e.get("date") == date) for e in hr):
            where = " and ".join(nums(f) for f in fs)
            hr.append({
                "date": date,
                "kind": "water connection",
                "description": (f"The Spring Valley Water Company recorded a new water service "
                                f"connection at {where} {street}."),
                "source": sid,
            })
        srcs = d.setdefault("sources", [])
        if not any(s.get("id") == sid for s in srcs):
            srcs.append({
                "id": sid,
                "name": f"Spring Valley Water Company tap records, {street}, leaf {leaf}",
                "label": "Spring Valley Water Company tap records, San Francisco Public Library (Internet Archive)",
                "query": f0["citation"]["url"],
                "retrieved": "2026-12-29",
            })
        # The gap against the roll's 1900 is only news where nothing else on the page
        # already dates the building before 1900 (Liberty Hill's National Register dates do).
        earlier = any(str(e.get("date", ""))[:4] < "1900" and e.get("kind") != "water connection"
                      for e in hr)
        for f in fs:
            if f.get("conflict") and not earlier:
                un = d.setdefault("unknowns", [])
                if f["conflict"] not in un:
                    un.append(f["conflict"])
        pagejson.save(p, d, fmt)
        for f in fs:
            f["publish"] = {"status": "published", "pr": pr}
        touched.append(page.strip("/"))
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print("\n".join(sorted(set(touched))))

if __name__ == "__main__":
    main()
