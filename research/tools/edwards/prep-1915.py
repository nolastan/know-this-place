#!/usr/bin/env python3
"""Merge the 1915 readers' files into one transcript for ../dpb/parse.py.

usage: prep-1915.py RUN_DIR out/r*.jsonl

Readers write contracts (`section: contract`, items c1, c2 …) and permits
(`section: permit`, items p1, p2 …) per leaf, in BRIEF-1915.md's form. This
writes RUN_DIR/all.jsonl with the fields parse.py and place.py read:
`issue_date` is the day the contract was filed (the leaf's running head) or
the day the permit was issued, `dated` the contract's own date. It drops a
line two readers both took (a list running across a range boundary), and
prints every owner kept as a firm so a person can be caught before anything
is written: an owner that is not plainly a firm or an institution is
replaced by "private".
"""
import json, re, sys

RUN = sys.argv[1]
FIRM = re.compile(r"\b(Co|Company|Inc|Corp|Corporation|Bros|Brothers|Club|Church|Society|Association|Assn|"
                  r"Bank|Trust|Hotel|Hospital|School|College|University|Lodge|Order|Temple|Congregation|"
                  r"Archbishop|Bishop|Sisters|Brothers|Fathers|League|Union|Exchange|Institute|Home|Asylum|"
                  r"City and County|State of California|United States|Board|Commission|Department|"
                  r"Estate Co|Investment|Realty|Land|Building|Bldg|Improvement|Impt|Mfg|Works|Mills?|"
                  r"Railway|Railroad|Ry|Packing|Laundry|Garage|Theatre|Theater|Market|Inc\.|Ltd|"
                  r"& Son|& Sons|Y M C A|Y W C A|Knights|Masonic|Odd Fellows|Parish|Mission|Synod|"
                  r"Presbyterian|Methodist|Baptist|Lutheran|Episcopal|Catholic|Hebrew|Jewish|Salvation Army)\b",
                  re.I)

STRONG = re.compile(r"\b(Co|Company|Inc|Corp|Corpn|Corporation|Club|Church|Society|Assn|Association|Bank|"
                    r"Hospital|College|University|Institute|Archbishop|City and County|United States|State of|"
                    r"Board|Commission|Trustees|Exposition|Lodge|Union|Congregation|Sisters|School|Temple|Ltd|"
                    r"Works|Laundry|Theater|Theatre|Hotel|Asylum|Railway)\b", re.I)
import os
FIX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixes-1915.json")))
rows, seen, firms = [], set(), {}
dropped = []
for p in sys.argv[2:]:
    for line in open(p):
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            print("bad line in", p, line[:80], file=sys.stderr)
            continue
        if d.get("_summary"):
            continue
        sec = d.get("section")
        if sec not in ("contract", "permit"):
            print("no section", p, line[:80], file=sys.stderr)
            continue
        key = (sec, d.get("leaf"), (d.get("location") or "").lower(), d.get("cost"), (d.get("work") or "").lower()[:40])
        if key in seen:
            continue
        seen.add(key)
        fx = FIX.get(f"{d.get('leaf')}:{d.get('item')}")
        if fx and fx[0] == "drop":
            dropped.append((d.get("leaf"), d.get("item"), fx[1]))
            continue
        if fx and fx[0] in ("no_contractor", "no_names"):
            d["contractor"] = "(owner)"
            if fx[0] == "no_names":
                d["architect"] = None
        # a contract printed twice (same location, contractor and price): the first is kept
        if sec == "contract" and d.get("location") and d.get("cost"):
            k2 = ("dup", (d.get("location") or "").lower(), (d.get("contractor") or "").lower(), d.get("cost"))
            if k2 in seen:
                dropped.append((d.get("leaf"), d.get("item"), "printed twice"))
                continue
            seen.add(k2)
        # a reader's placeholder ("(withheld: …)", "(owners)") is never a name to print
        if (d.get("architect") or "").startswith("("):
            d["architect"] = None
        if (d.get("contractor") or "").startswith("(") and d["contractor"] != "(owner)":
            d["contractor"] = "(owner)"
        own = (d.get("owner") or "private").strip()
        # "Smith Bros", "& Son" owning a dwelling may be a family, not a firm: an owner is
        # named only with a plain corporate or institutional word (Hale Bros is lost; no one is exposed)
        if own.lower() not in ("private", "") and (not FIRM.search(own) or not STRONG.search(own)):
            print("owner not plainly a firm, written private:", p, d.get("leaf"), d.get("item"), file=sys.stderr)
            own = "private"
        if own != "private":
            firms[own] = firms.get(own, 0) + 1
        d["owner"] = own
        d["item"] = str(d.get("item") or "")
        if sec == "contract":
            d["issue_date"] = d.get("recorded") or d.get("dated")
        else:
            d["issue_date"] = d.get("permit_date") or d.get("recorded")
            d.pop("dated", None)
            d.pop("filed", None)
        if not d["issue_date"]:
            print("no date", p, d.get("leaf"), d.get("item"), file=sys.stderr)
            continue
        d["src"] = p.rsplit("/", 1)[-1]
        rows.append(d)
with open(f"{RUN}/all.jsonl", "w") as f:
    for d in rows:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
from collections import Counter
print(Counter(d["section"] for d in rows), len(firms), "firm owners;", len(dropped), "dropped")
json.dump(dropped, open(f"{RUN}/dropped.json", "w"), indent=0)
json.dump(firms, open(f"{RUN}/firm-owners.json", "w"), indent=1, ensure_ascii=False)
