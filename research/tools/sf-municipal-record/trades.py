#!/usr/bin/env python3
"""Pull the trade permits out of the Municipal Record's permit lists.

Reads every `<id>.txt` (Internet Archive _djvu.txt) in the corpus directory and
prints one JSON row per entry under a Cabinet Shop, Planing Mill, Furnace,
Cupola Furnace, Dyeing and Cleaning Works, Wood Working Shop or Spur Track
heading, with the list
stage it sat under (referred / print / granted / denied) and the nearest
preceding Thursday issue date.

    python3 research/tools/sf-municipal-record/trades.py research/corpora/sf-municipal-record > rows.jsonl
"""
import json, re, sys, pathlib

KINDS = [
    ("cupola furnace", r"Cupola\s+Furnace"),
    ("furnace", r"Furnaces?|Fu\S{0,2}rna\S{1,3}"),
    ("cabinet shop", r"Cabinet\s+Shops?"),
    ("planing mill", r"Planing\s+Mills?"),
    ("dyeing and cleaning works", r"(?:Dyeing\s+and\s+Cleaning|Cleaning\s+and\s+Dyeing)(?:\s+Works)?"),
    ("spur track", r"Spur\s+Tracks?"),
    ("woodworking shop", r"Wood[\s-]*working(?:\s+and\s+Cabinet\s+Factory|\s+\S{2,16})?"),
]
KIND_RE = re.compile(r"(?i)^(?P<kind>" + "|".join(f"(?:{p})" for _, p in KINDS) + r")\s*[\.,]?\s*(?:—|--|-|~|\.)\s*(?P<rest>.*)")
# any other heading of a permit list ends the block
OTHER_HEAD = re.compile(r"^[A-Z][A-Za-z\^&' ]{2,40}\s*[\.]?\s*(?:—|--)\s*")
MONTHS = "JANUARY FEBRUARY MARCH APRIL MAY JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER".split()
DATE_RE = re.compile(r"THURSDAY,?\s+(" + "|".join(MONTHS) + r")\s+(\d{1,2})[,.]?\s+(19\d\d)", re.I)
# checked in this order: a section title "PERMITS GRANTED BY BOARD" is
# followed by its own "Referred to Fire Committee" sub-list, so the last short
# stage line before an entry wins. "Recommended and Finally Passed" (a misprint
# of 7 Dec 1922) is a grant, so "granted" is tested before "print".
STAGES = [
    ("applied", re.compile(r"(Applications|Petitions|will\s+be\s+(heard|considered))", re.I)),
    ("referred", re.compile(r"Referr", re.I)),
    ("denied", re.compile(r"(Denied|Refused)", re.I)),
    ("granted", re.compile(r"(Permits?\s+Granted|Granted\s+and|Final(ly)?\s+Pass|Finaliy|I<niiidly)", re.I)),
    ("print", re.compile(r"(Passed\s+to\s+Print|Recommended)", re.I)),
]


def kind_of(head):
    for k, p in KINDS:
        if re.fullmatch(p, head, re.I):
            return k
    return head


def scan(path):
    lines = [re.sub(r"\s+", " ", l).strip() for l in open(path, encoding="utf-8", errors="replace")]
    date, stage, stage_line = None, None, None
    i = 0
    while i < len(lines):
        l = lines[i]
        m = DATE_RE.search(l)
        if m:
            date = f"{m.group(3)}-{MONTHS.index(m.group(1).upper())+1:02d}-{int(m.group(2)):02d}"
            stage = None
        if len(l) < 60 and not KIND_RE.match(l) and not re.search(r"Resolution|granted\s+by|granted\s+to", l, re.I) \
                and not (re.search(r"—|--", l) and not re.match(r"Perm", l, re.I)):
            for s, r in STAGES:
                if r.search(l):
                    stage, stage_line = s, i
                    break
        km = KIND_RE.match(l)
        if km:
            buf = [km.group("rest")]
            j = i + 1
            while j < len(lines) and lines[j] and not OTHER_HEAD.match(lines[j]):
                buf.append(lines[j]); j += 1
            text = re.sub(r"-\s+(?=[a-z])", "", " ".join(buf)).strip()
            for part in re.split(r";\s*", text):
                if len(part) < 8:
                    continue
                yield {"file": path.name, "line": i + 1, "date": date,
                       "stage": stage, "stage_dist": (i - stage_line) if stage_line is not None else None,
                       "kind": kind_of(km.group("kind")), "text": part}
            i = j
            continue
        i += 1


def main():
    d = pathlib.Path(sys.argv[1])
    for p in sorted(d.glob("*.txt")):
        for row in scan(p):
            print(json.dumps(row))


if __name__ == "__main__":
    main()
