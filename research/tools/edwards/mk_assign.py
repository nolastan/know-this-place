#!/usr/bin/env python3
"""Find the list leaves of a 1910s Edwards Abstract volume from its OCR, and split
the volume into reader ranges.

usage: mk_assign.py CORPUS_DIR READERS
  CORPUS_DIR holds the item's hocr_searchtext.txt.gz and hocr_pageindex.json.gz.
  Writes CORPUS_DIR/leaves.json (per image: date in the running head, contract
  heading, permit heading, MISCELLANEOUS PAPERS) and CORPUS_DIR/assign.json
  (READERS contiguous ranges of about equal list leaves, each with its hint leaves).

hOCR page i is image n(i-1). The page index's offsets are characters of the
decoded text, not bytes of the gzip. The heading finder misses about one issue
in ten, which is why a reader looks at every MISCELLANEOUS PAPERS leaf too.
"""
import datetime, gzip, json, re, sys

d, R = sys.argv[1], int(sys.argv[2])
txt = gzip.open(f"{d}/hocr_searchtext.txt.gz", "rt").read()
idx = json.load(gzip.open(f"{d}/hocr_pageindex.json.gz", "rt"))
HEAD = re.compile(r"(MONDAY|TUESDAY|WEDNESDAY|THURSDAY|FRIDAY|SATURDAY)[,.]?\s+([A-Z]+)\s*\.?\s*(\d{1,2})[,.]?\s*(19\d\d)")
leaves = []
for i, (a, b, *_) in enumerate(idx):
    if i == 0:
        continue
    p = txt[a:b].upper()
    m = HEAD.search(p[:600])
    date = None
    if m:
        try:
            date = datetime.datetime.strptime(f"{m.group(2)[:3]} {m.group(3)} {m.group(4)}", "%b %d %Y").date().isoformat()
        except ValueError:
            pass
    leaves.append({"n": i - 1, "date": date,
                   "contracts": bool(re.search(r"BUILDING\s+CONTRACT", p)),
                   "permits": bool(re.search(r"BUILDING\s+PERMIT", p)),
                   "misc": "MISCELLANEOUS PAPERS" in p})
json.dump(leaves, open(f"{d}/leaves.json", "w"), indent=0)
listy = [l for l in leaves if l["contracts"] or l["permits"] or l["misc"]]
per = len(listy) / R
ranges, start = [], leaves[0]["n"]
for k in range(1, R):
    cut = listy[int(k * per)]["n"]
    # start the next range at the front page of the issue: back up to the first
    # leaf whose running head carries the cut leaf's date
    dt = next((l["date"] for l in leaves if l["n"] == cut), None)
    while dt and any(l["n"] == cut - 1 and l["date"] == dt for l in leaves):
        cut -= 1
    ranges.append([start, cut - 1])
    start = cut
ranges.append([start, leaves[-1]["n"]])
out = []
for a, b in ranges:
    ls = [l for l in leaves if a <= l["n"] <= b]
    out.append({"range": [a, b],
                "dates": [ls[0]["date"], next((l["date"] for l in reversed(ls) if l["date"]), None)],
                "heading_leaves": [l["n"] for l in ls if l["contracts"] or l["permits"]],
                "misc_leaves": [l["n"] for l in ls if l["misc"]]})
json.dump(out, open(f"{d}/assign.json", "w"), indent=1)
for o in out:
    print(o["range"], o["dates"], len(o["heading_leaves"]), len(o["misc_leaves"]))
