#!/usr/bin/env python3
"""Merge the 1906 readers' transcripts into one file the dpb pipeline reads.

usage: clean1906.py OUT.jsonl reader-*.jsonl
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
        "44:4": "reprint of 36:2", "24:2": "reprint of 16:1", "537:3": "reprint of 533:5"}
NOT_CORRECTION = {"488:15"}

out = open(sys.argv[1], "w")
n = 0
for p in sys.argv[2:]:
    for line in open(p):
        line = line.strip()
        if not line:
            continue
        d = json.loads(line)
        if d.get("_summary"):
            continue
        d["item"] = str(d["item"])
        k = f'{d["leaf"]}:{d["item"]}'
        if k in DROP:
            continue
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
