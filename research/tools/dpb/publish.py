#!/usr/bin/env python3
"""Publish resolved, not-held findings onto their pages. usage: publish.py FINDINGS PR [PAGES_OUT]"""
import datetime, json, sys, os, re
sys.path.insert(0, "research/tools")
import pagejson

FP, PR = sys.argv[1], sys.argv[2]
# DPB_SID formats a page's source id from the locator's issue date and leaf;
# the Edwards Abstract cites by volume and page image: "edwards-abstract-1906-n{leaf}"
SID = os.environ.get("DPB_SID", "daily-pacific-builder-{date}-n{leaf}")
TITLE = os.environ.get("DPB_TITLE", "Daily Pacific Builder")
COLL = os.environ.get("DPB_COLL", "Daily Pacific Builder, San Francisco Public Library (Internet Archive)")


def sid_of(f):
    loc = f["citation"]["locator"].split(" : ")[0]
    return SID.format(date=loc[:10], leaf=loc.split("-n")[1])
data = json.load(open(FP))
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def label(iso):
    y, m, d = iso.split("-")
    return f"{TITLE}, {int(d)} {MONTHS[int(m) - 1]} {y}"


groups = {}
for f in data["findings"]:
    r = f["resolution"]
    if r.get("status") != "resolved" or (f.get("publish") or {}).get("status"):
        continue
    # a trade contract folded into its building's main contract (edwards/fold.py) files under that entry's date
    groups.setdefault((r["path"], f["extra"].get("_group_date") or f["date"]), []).append(f)

pages_touched = set()
for (path, date), fs in sorted(groups.items()):
    dj = path.strip("/") + "/data.json"
    if not os.path.exists(dj):
        print("NO PAGE", path, [f["id"] for f in fs])
        continue
    page, fmt = pagejson.load(dj)
    hr = page.setdefault("historical_record", [])
    srcs = page.setdefault("sources", [])
    ids = []
    for f in fs:
        loc = f["citation"]["locator"].split(" : ")[0]
        sid = sid_of(f)
        if sid not in ids:
            ids.append(sid)
        if not any(s.get("id") == sid for s in srcs):
            srcs.append({"id": sid, "name": label(loc[:10]),
                         "label": COLL,
                         "query": f["citation"]["url"], "retrieved": datetime.date.today().isoformat()})
    if len(fs) == 1:
        desc = fs[0]["description"]
    else:
        desc = next((f["extra"]["_merged"] for f in fs if f["extra"].get("_merged")), None) or " ".join(f["description"] for f in fs)
    tl = [f for f in fs if not f["extra"].get("_credit_only")]
    if tl and len(tl) < len(fs):
        desc = next((f["extra"]["_merged"] for f in tl if f["extra"].get("_merged")), None) or " ".join(f["description"] for f in tl)
    entry = {"date": date, "kind": fs[0]["kind"] if len({f['kind'] for f in fs}) == 1 else "building contract",
             "description": desc}
    tids = []
    for f in tl:
        sid = sid_of(f)
        if sid not in tids:
            tids.append(sid)
    entry["source"] = tids[0] if len(tids) == 1 else tids
    if not tl:
        pass
    elif any(e.get("description") == desc for e in hr):
        print("ALREADY", path)
    else:
        i = next((k for k, e in enumerate(hr) if (e.get("date") or "") > date), len(hr))
        hr.insert(i, entry)
    b = page.get("building") or {}
    for f in fs:
        x = f["extra"]
        if f["kind"] == "building contract" and x.get("_credit"):
            if x.get("architect") and not b.get("architect"):
                b["architect"] = x["architect"]
            if x.get("_builder") and x.get("contractor") and not b.get("builder"):
                b["builder"] = x["contractor"]
    if b:
        page["building"] = b
    pagejson.save(dj, page, fmt)
    pages_touched.add(path.strip("/"))
    for f in fs:
        f["publish"] = {"status": "published", "pr": PR}
        if f["extra"].get("_credit_only"):
            f["publish"]["note"] = "Only the architect credit was new: the page already dates this contract from another source, so no timeline entry was added."
for f in data["findings"]:
    for k in [k for k in f.get("extra", {}) if k.startswith("_")]:
        del f["extra"][k]
json.dump(data, open(FP, "w"), indent=1, ensure_ascii=False)
open(sys.argv[3] if len(sys.argv) > 3 else "pages.txt", "w").write("\n".join(sorted(pages_touched)))
print(len(pages_touched), "pages")
