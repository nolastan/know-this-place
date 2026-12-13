#!/usr/bin/env python3
"""Merge the readers' transcripts of the 1906-07 item into one file the dpb
pipeline reads. Leaf numbers are unique across the item, so one DROP serves
the 1906 and the 1907 issues.

usage: clean.py OUT.jsonl reader-*.jsonl
- an owner is kept only where it reads as a firm or institution; a partnership
  of surnames ("X & Y", "X, Y & Z") is written private
- the dpb pipeline files a "dated" paragraph under that date
- DROP lists paragraphs (leaf:item) the paper itself cancelled or withdrew
- a reader's "correction" that is a new contract replacing a withdrawn one is
  an ordinary row
"""
import json, re, sys

FIRM = re.compile(r"\b(Co|Company|Corporation|Inc|Bros|Brothers|Bank|Society|Socy|Church|Archbishop|Bishop|"
                  r"Association|Assn|Union|Hospital|Asylum|College|School|Club|Lodge|Order|Hotel|Ry|Railway|"
                  r"Railroad|Exchange|Board|Trustees of|City and County|Committee|Temple|Congregation|Hall|"
                  r"Estate Co|Investment|Realty|Land|Trust|Sisters|Fathers|Brotherhood|Council|League|"
                  r"University|Institute|Home|Orphan|Benevolent)\b", re.I)
DROP = {"415:12": "cancelled (leaf 434)", "484:14": "withdrawn (correction, leaf 488)",
        "44:1": "reprint of 34:1", "44:2": "reprint of 34:2", "44:3": "reprint of 36:1",
        "44:4": "reprint of 36:2", "24:2": "reprint of 16:1", "537:3": "reprint of 533:5",
        # 1907
        "1293:1": "reprint of 1289:4", "1607:4": "filed in duplicate with 1607:1", "1225:7": "printed twice (1225:3)",
        "1489:3": "cancelled (leaf 1489)", "1533:2": "cancelled (leaf 1534)"}
NOT_CORRECTION = {"488:15"}
# a printed correction -> (the row it corrects, the corrected location); None: nothing to apply here
CORRECT = {"1440:9": ("1436:4", "W 22d 73 N California N 27 x W 57-6"),
           "1696:11": ("1575:1", 'W 5th av 175 N "K"'),      # "175 S J" of the contract filed 8 Nov
           "1575:7": None}                                   # recasts a 1906 deed; no fields


rows = []
for p in sys.argv[2:]:
    for line in open(p):
        line = line.strip()
        if line:
            rows.append(json.loads(line))
fix = {t[0]: (k, t[1]) for k, t in CORRECT.items() if t}
out = open(sys.argv[1], "w")
n = 0
for d in rows:
        if d.get("_summary"):
            continue
        d["item"] = str(d["item"])
        k = f'{d["leaf"]}:{d["item"]}'
        if k in DROP or k in CORRECT:
            continue
        if k in fix:
            d["location"] = fix[k][1]
            d["corrected_by"] = [fix[k][0]]
        if k in NOT_CORRECTION:
            d["correction"] = False
        own = d.get("owner")
        if own:
            own = re.sub(r"\s*\(.*?\)\s*$", "", own)          # "Glaser Bros (jointly with ...)"
            if re.search(r"Archbishop", own):
                own = "Roman Catholic Archbishop of San Francisco"
            if " or " in own:                                   # a reader's doubt between two firms
                own = "private"
            d["owner"] = own
        if own and own != "private" and not FIRM.search(own):
            d["owner"] = "private"
        if d.get("contractor") and re.fullmatch(r"\(?owner\)?", d["contractor"], re.I):
            d["contractor"] = "(owner)"
        d["note"] = ""          # readers' notes stay in the scratchpad (LESSONS: never carry a note field)
        out.write(json.dumps(d, ensure_ascii=False) + "\n")
        n += 1
print(n, "rows")
