#!/usr/bin/env python3
"""Decline contracts a page already carries from another list (the Call's
1906 contract column, mostly). usage: repeats.py FINDINGS

A repeat: an entry on the page dated within 60 days that states the same
cost, or within 30 days that names the same contractor. Where the page has no architect and the contract names one, the
finding is kept for the credit only (no timeline entry)."""
import json, re, sys, datetime
sys.path.insert(0, "research/tools")
FP = sys.argv[1]
d = json.load(open(FP))
def dt(s):
    try:
        return datetime.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None
n = c = 0
for f in d["findings"]:
    r = f["resolution"]
    if r["status"] != "resolved" or not r.get("path") or (f.get("publish") or {}).get("status"):
        continue
    try:
        page = json.load(open(r["path"].strip("/") + "/data.json"))
    except FileNotFoundError:
        continue
    cost = f["extra"].get("cost_usd")
    money = f"${cost:,}" if cost else None
    con = f["extra"].get("contractor") or ""
    words = [w for w in re.findall(r"[A-Z][a-z]{3,}", con) if w not in ("Bros", "Company", "Construction", "Building", "Sons")]
    key = max(words, key=len) if words else None
    d0 = dt(f["date"])
    # the issue that printed it: a contract let months before it was filed (Edwards prints
    # "Sept 26, 06" in January 1907) sits on the page under the filing date
    d1 = dt(f["citation"]["locator"][:10])
    for e in page.get("historical_record", []):
        de = dt(e.get("date"))
        desc = e.get("description") or ""
        gap = min(abs((de - x).days) for x in (d0, d1) if x) if de and (d0 or d1) else None
        # the same cost within 60 days (the Call printed some 1907 contracts seven weeks
        # after Edwards dated them), or the contractor's name within 30
        if gap is not None and ((money and money in desc and gap <= 60) or (key and key in desc and gap <= 30)):
            src = e.get("source")
            src = src if isinstance(src, str) else ", ".join(src or [])
            arch = f["extra"].get("architect")
            if arch and not (page.get("building") or {}).get("architect") and f["extra"].get("_credit"):
                f["extra"]["_credit_only"] = True
                c += 1
            else:
                f["publish"] = {"status": "declined",
                                "note": f"The page already dates this contract ({e['date']}, {money or key}) from {src}; not entered twice."}
                n += 1
            break
json.dump(d, open(FP, "w"), indent=1, ensure_ascii=False)
print(n, "declined as repeats;", c, "kept for the architect credit only")
