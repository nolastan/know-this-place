#!/usr/bin/env python3
"""Map a readable-OCR Edwards volume (1915 on): each image leaf's issue and its
contract / permit headings, and write one OCR hint file per leaf.

usage: leaves.py CORPUS_DIR RUN_DIR
CORPUS_DIR holds the item's hocr_pageindex.json.gz and hocr_searchtext.txt.gz.
The page index's first two numbers are CHARACTER offsets into the decoded
search text (not bytes); hOCR page i is image n i (this item has no
leading blank leaf offset: page 0 is image n0). Writes RUN_DIR/leaves.json and
RUN_DIR/hints/nN.txt.
"""
import gzip, json, os, re, sys

CORPUS, RUN = sys.argv[1], sys.argv[2]
idx = json.load(gzip.open(f"{CORPUS}/hocr_pageindex.json.gz"))
txt = gzip.open(f"{CORPUS}/hocr_searchtext.txt.gz").read().decode()
os.makedirs(f"{RUN}/hints", exist_ok=True)
MON = "JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER"
out = []
for i, e in enumerate(idx):
    t = txt[e[0]:e[1]]
    u = t.upper()
    rec = re.search(rf"DOCUMENTS RECORDED[^\n]*?({MON})[ .,]+(\d{{1,2}})", u)
    no = re.search(r"\bNo\.? ?(\d{4})\b", t[:600])
    pm = re.search(rf"PUBLIC WORKS[ ,]*({MON})[ .,]+(\d{{1,2}})", u)
    row = {"leaf": i,
           "contracts": bool(re.search(r"BUILD\w* CONTRACT", u)),
           "permits": bool(re.search(r"BUILD\w* PERMIT", u)),
           "contractor_lines": len(re.findall(r"contractor", t, re.I)),
           "recorded": f"{rec.group(1).title()} {rec.group(2)}" if rec else None,
           "permit_day": f"{pm.group(1).title()} {pm.group(2)}" if pm else None,
           "masthead_no": no.group(1) if no and "ABSTRACT" in u[:800] else None,
           "chars": len(t)}
    out.append(row)
    if row["contracts"] or row["permits"] or row["contractor_lines"] > 2:
        open(f"{RUN}/hints/n{i}.txt", "w").write(t)
json.dump(out, open(f"{RUN}/leaves.json", "w"), indent=0)
hit = [r for r in out if r["contracts"] or r["permits"] or r["contractor_lines"] > 2]
print(len(out), "leaves;", len(hit), "with a heading or contractor lines;",
      sum(1 for r in out if r["masthead_no"]), "mastheads")
