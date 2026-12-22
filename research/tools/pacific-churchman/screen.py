"""Screen Pacific Churchman OCR for San Francisco church-building news.

usage: python3 -I screen.py TXT_DIR > candidates.jsonl

Each issue's _djvu.txt is split into paragraphs (blank-line separated, then
joined into windows of three). A window is kept when it names a San Francisco
Episcopal church or institution from NAMES (or "San Francisco" with a church
word) AND a building word from BUILD. The output is for a human reader; nothing
here decides a fact. Kept: a paragraph with a building word that names one of
NAMES, unless the window names another city and nothing that is only San
Francisco's. Advertisement-shaped paragraphs (phone exchanges, runs of
capitals) are dropped. 2026-12-21: 496 issues -> 467 windows.
"""
import json, pathlib, re, sys

NAMES = [
    r"Grace Cathedral", r"Grace Church", r"Cathedral (?:House|School|Close|Crypt|Chapter)",
    r"Diocesan House", r"Huntington (?:Hall|Close)", r"Church Divinity School",
    r"St\.? ?Luke'?s", r"Trinity Church", r"St\.? ?Paul'?s", r"St\.? ?Mary the Virgin",
    r"St\.? ?John the Evangelist", r"St\.? ?James'?", r"St\.? ?Stephen'?s", r"Advent",
    r"All Saints", r"Holy Innocents", r"St\.? ?Peter'?s", r"St\.? ?Aidan'?s",
    r"St\.? ?Francis", r"Incarnation", r"St\.? ?Cyprian'?s", r"True Sunshine",
    r"Sei Ko Kai", r"Christ Church", r"Good Samaritan", r"St\.? ?Dunstan'?s",
    r"Epiphany", r"St\.? ?Barnabas", r"Holy Trinity", r"St\.? ?Andrew'?s",
    r"St\.? ?Matthew'?s", r"St\.? ?Clement'?s", r"Transfiguration", r"St\.? ?Martin'?s",
    r"St\.? ?Thomas", r"Church Home", r"Canon Kip", r"Seamen'?s (?:Institute|Church)",
    r"Old St\.? ?Mary", r"St\.? ?Dorothy", r"St\.? ?Margaret'?s", r"Holy Spirit",
    r"St\.? ?Anne'?s", r"Calvary", r"Emmanuel", r"St\.? ?Timothy", r"Ascension",
    r"Redeemer", r"St\.? ?George'?s", r"Good Shepherd", r"St\.? ?Mark'?s",
]
NAME_RE = re.compile("|".join(NAMES), re.I)
SF_RE = re.compile(r"San Francisco|S\. ?F\.", re.I)
BUILD_RE = re.compile(
    r"corner[- ]?stone|ground[- ]?break|broke ground|ground was broken|consecrat\w* (?:the|of|its|a) (?:new )?(?:church|chapel|building)|"
    r"\bdedicat\w+ (?:the|of|its|a) (?:new )?(?:church|chapel|building|parish|hall|house)|new (?:church|chapel|parish house|parish hall|building|rectory|guild hall)|"
    r"\barchitect|contractor|contract (?:was|has been) (?:let|awarded|signed)|plans (?:have been|were) (?:drawn|accepted|approved)|"
    r"remodel|enlarg|rebuil|reconstruct|new site|purchased (?:a|the) (?:lot|site|property)|sold (?:the|its) (?:church|property)|"
    r"(?:church|chapel|building|parish house|parish hall|rectory) (?:was|is|has been|will be) (?:completed|erected|built|moved|torn down|demolished|opened)", re.I)
OTHER_CITY = re.compile(r"\b(Oakland|Berkeley|Alameda|San Jose|Palo Alto|Sacramento|Stockton|Fresno|San Rafael|Marin|Burlingame|San Mateo|Redwood|Santa Rosa|Petaluma|Vallejo|Napa|Monterey|Salinas|Hayward|Richmond|Mill Valley|Sausalito|Los Gatos|Menlo|Santa Cruz|Reno|Nevada|Honolulu|Hawaii|Philippines|Hankow|Japan|China)\b")

# names that, in this diocese, mean a San Francisco building on their own
SF_ONLY = re.compile(r"Grace Cathedral|Cathedral (?:House|School|Close|Crypt)|Diocesan House|Huntington Hall|"
    r"St\.? ?Mary the Virgin|St\.? ?John the Evangelist|Holy Innocents|St\.? ?Aidan|Church of the Incarnation|"
    r"St\.? ?Cyprian|True Sunshine|Sei Ko Kai|St\.? ?Dunstan|Canon Kip|St\.? ?Luke'?s Hospital|Church of the Advent|"
    r"Nob Hill|Mission District|Sunset District|Richmond District|Western Addition|Ingleside|Excelsior|Potrero|Bayview|Visitacion|Golden Gate Park", re.I)
AD = re.compile(r"\b[A-Z][A-Za-z]+ \d-\d{4}\b|\b(?:Phone|Tel\.|Telephone)\b|[A-Z]{4,}(?: [A-Z&.]{2,}){3,}")

def main(d):
    for f in sorted(pathlib.Path(d).glob("*.txt")):
        text = f.read_text(errors="replace")
        paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", text)]
        paras = [p for p in paras if p]
        seen = set()
        for i in range(len(paras)):
            w = " ".join(paras[max(0, i - 1): i + 2])
            p = paras[i]
            if not BUILD_RE.search(p):
                continue
            if AD.search(p):
                continue
            named = NAME_RE.search(p)
            sf = SF_RE.search(w) or SF_ONLY.search(p)
            if not named or (OTHER_CITY.search(w) and not sf):
                continue
            # a window naming another city and not San Francisco is usually that city's parish
            if OTHER_CITY.search(p) and not SF_RE.search(p):
                continue
            key = p[:120]
            if key in seen:
                continue
            seen.add(key)
            print(json.dumps({"issue": f.stem, "para": i, "text": w[:1800]}))

if __name__ == "__main__":
    main(sys.argv[1])
