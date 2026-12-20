#!/usr/bin/env python3
"""Parse a contract transcript's locations into corner.py batch lines.

usage: DPB_YEAR=1910 parse.py OUT_DIR transcripts/*.jsonl   (DPB_YEAR defaults to 1908)
writes OUT_DIR/rows.json (merged rows with parse) and OUT_DIR/batch.jsonl
"""
import json, os, re, sys
YEAR = int(os.environ.get("DPB_YEAR", "1908"))
sys.path.insert(0, "research/tools")
import resolve_eas as r

NAMES = {}
for x in r.street_names():
    NAMES.setdefault(x.get("street_name",""), set()).add(x.get("street_type"))

ORD_WORDS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6,
             "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10, "eleventh": 11,
             "twelfth": 12, "thirteenth": 13, "fourteenth": 14, "fifteenth": 15,
             "sixteenth": 16, "seventeenth": 17, "eighteenth": 18, "nineteenth": 19,
             "twentieth": 20, "twenty-first": 21, "twenty-second": 22, "twenty-third": 23,
             "twenty-fourth": 24, "twenty-fifth": 25, "twenty-sixth": 26,
             "twenty-seventh": 27, "twenty-eighth": 28, "twenty-ninth": 29,
             "thirtieth": 30, "thirty-first": 31, "thirty-second": 32,
             "thirty-third": 33, "thirty-fourth": 34, "thirty-fifth": 35,
             "thirty-sixth": 36, "thirty-seventh": 37, "thirty-eighth": 38,
             "thirty-ninth": 39, "fortieth": 40, "forty-first": 41, "forty-second": 42,
             "forty-third": 43, "forty-fourth": 44, "forty-fifth": 45,
             "forty-sixth": 46, "forty-seventh": 47, "forty-eighth": 48}
# 1909 renames (pure renames; numbers carried over)
RENAME = {"DUPONT": "GRANT", "BERLIN": "BRUSSELS", "H": "LINCOLN", "I": "IRVING", "J": "JUDAH", "K": "KIRKHAM",
          "L": "LAWTON", "M": "MORAGA", "N": "NORIEGA", "O": "ORTEGA", "P": "PACHECO",
          "Q": "QUINTARA", "R": "RIVERA", "S": "SANTIAGO", "T": "TARAVAL", "U": "ULLOA",
          "V": "VICENTE", "W": "WAWONA", "A": "ANZA", "B": "BALBOA", "C": "CABRILLO",
          "D": "FULTON", "POINT LOBOS": "GEARY", "CLARA": "ORD", "HAYES": "HAYES",
          "DOUGLAS": "DOUGLASS", "DEVISADERO": "DIVISADERO", "ARMY": "CESAR CHAVEZ",
          "GRENWICH": "GREENWICH", "LEGUNA": "LAGUNA", "VARRENNES": "VARENNES", "FAIR OAK": "FAIR OAKS", "PT LOBOS": "GEARY", "PT. LOBOS": "GEARY", "LYONS": "LYON",
          "ELSWORTH": "ELLSWORTH", "SACTO": "SACRAMENTO", "BORDMAN": "BOARDMAN", "WEST MISSION": "OTIS", "CENTRAL": "CENTRAL", "TREMONT": "DOWNEY", "DEETH": "CORNWALL", "LILLY": "LILY", "HARDY": "HARDIE", "RIDLEY": "DUBOCE", "COURTLAND": "CORTLAND", "MIRIMAR": "MIRAMAR",
          "CHAPUTAPEC": "CHAPULTEPEC", "HARRIETT": "HARRIET", "SILIMAN": "SILLIMAN", "HILIRATIS": "HILIRITAS", "NEWCOMBE": "NEWCOMB", "ST MARYS": "SAINT MARYS", "HAMBURG": "HOLYOKE", "UNION SQUARE": "MAIDEN", "UNION SQ": "MAIDEN", "OFARRELL": "OFARRELL", "SAN JOSE": "SAN JOSE",
          "DE HARO": "DE HARO", "SOUTH PARK": "SOUTH PARK", "TWIN PEAKS": "TWIN PEAKS",
          "VAN NESS": "VAN NESS", "GOLDEN GATE": "GOLDEN GATE",
          # 1917 Edwards Abstract spellings
          "ST FRANCIS": "SAINT FRANCIS", "ST. FRANCIS": "SAINT FRANCIS", "ALAMANY": "ALEMANY",
          "EMBARCADERO": "THE EMBARCADERO", "MONTICITO": "MONTECITO"}
TYPE_WORDS = {"ST": "ST", "STREET": "ST", "STS": "ST", "AVES": "AVE", "AV": "AVE", "AVE": "AVE", "AVENUE": "AVE",
              "BLVD": "BLVD", "BOULEVARD": "BLVD", "PL": "PL", "PLACE": "PL",
              "TER": "TER", "TERRACE": "TER", "WAY": "WAY", "CT": "CT", "COURT": "CT",
              "ALY": "ALY", "ALLEY": "ALY", "RD": "RD", "ROAD": "RD", "LANE": "LN", "LN": "LN",
              "PARK": "PARK", "DR": "DR", "DRIVE": "DR"}
SIDES = {"N", "S", "E", "W", "NE", "NW", "SE", "SW"}


def street(raw):
    """Printed street -> (EAS name, EAS type or None, printed type, note) or None."""
    s = re.sub(r"\([^)]*\)", "", raw).strip().strip(".,").replace("'", "").replace("’", "")
    s = re.sub(r"\s+", " ", s)
    toks = s.upper().split(" ")
    ptype = None
    if len(toks) > 1 and toks[-1].strip(".") in TYPE_WORDS:
        ptype = TYPE_WORDS[toks[-1].strip(".")]
        toks = toks[:-1]
    name = " ".join(toks).strip(".")
    low = name.lower()
    num = None
    m = re.match(r"^(\d+)(ST|ND|RD|TH|D)?$", name)     # 1906 prints "3d", "22d"
    if m:
        num = int(m.group(1))
    elif low in ORD_WORDS:
        num = ORD_WORDS[low]
    note = ""
    if num is not None:
        base = f"{num:02d}" + r._ordinal_suffix(num).upper() if num < 10 else f"{num}{r._ordinal_suffix(num).upper()}"
        if ptype == "AVE" and num == 1:
            return ("ARGUELLO", "BLVD", ptype, "First Avenue is Arguello Boulevard")
        if ptype is None:
            # numbered street printed without type: decided later (both tried)
            return (base, None, None, "numbered name printed without a type")
        if ptype not in ("ST", "AVE"):
            ptype = "ST"
        return (base, ptype, ptype, "")
    if name == "MONTGOMERY" and ptype == "AVE":
        # Montgomery Avenue became Columbus Avenue in 1909; Montgomery Street is another street
        return ("COLUMBUS", "AVE", ptype, "Montgomery Avenue is Columbus Avenue today")
    if name in RENAME:
        new = RENAME[name]
        if new != name:
            note = f"{name.title()} is {new.title()} today"
        name = new
    if name not in NAMES:
        sq = name.replace(" ", "")
        hit = [n for n in NAMES if n.replace(" ", "") == sq]
        if hit:
            name = hit[0]
        else:
            return None
    types = NAMES[name]
    if ptype and ptype in types:
        return (name, ptype, ptype, note)
    if len(types) == 1:
        return (name, next(iter(types)), ptype, note)
    return (name, None, ptype, note)


FT = r"\d+(?:\.\d+)?(?:\s*\d/\d)?"


def feet(tok):
    """'149.10' -> 149.833 ; '20.5 1/2' -> 20.4583 (20 ft 5.5 in); '100' -> 100."""
    tok = tok.strip()
    m = re.match(r"^(\d+)(?:\.(\d+))?(?:\s*(\d)/(\d))?$", tok)
    if not m:
        return None
    ft = int(m.group(1))
    inch = int(m.group(2)) if m.group(2) else 0
    if m.group(3):
        inch += int(m.group(3)) / int(m.group(4))
    if inch >= 12:
        return None
    return round(ft + inch / 12, 3)


def lot_str(f):
    ft = int(f)
    inch = round((f - ft) * 12)
    return f"{ft}:{inch}" if inch else f"{ft}"


def parse(loc):
    """-> dict with mode and fields, or {'mode': None, 'why': ...}"""
    if not loc:
        return {"mode": None, "why": "no location printed or read"}
    s = re.sub(r"\s+", " ", loc.strip().rstrip("."))
    s = s.replace('"', "").replace("½", " 1/2").replace("¼", " 1/4").replace("¾", " 3/4").replace("⅛", " 1/8").replace("⅜", " 3/8").replace("⅝", " 5/8").replace("⅞", " 7/8")
    s = re.sub(r"\s+", " ", s)
    # 1906 wordings: "lot on W Valencia ...", "at 1314 Harrison", "— Lexington ...",
    # "S E cor Clay and Tay sts", "southwest 4th and Mission"
    s = re.sub(r"^(?:[—-]+ ?|lots? on |at |bldg on )", "", s, flags=re.I)
    s = re.sub(r"^([NS]) ?([EW]) cor(?:ner)?\.? (?:of )?", r"\1\2 ", s)
    s = re.sub(r"^(north|south)(east|west) (?:cor(?:ner)? (?:of )?)?",
               lambda m: m.group(1)[0].upper() + m.group(2)[0].upper() + " ", s, flags=re.I)
    s = re.sub(r"(?<= and )(.+?) sts\b", r"\1", s)
    s = re.sub(r"\s+\((?:[A-Z]|So|rear)\)", "", s)          # "Lincoln Way (H)", "Page No. 820 (rear)"
    s = re.sub(r"(\d|[NSEW])\s*[xX]\s*(?=[NSEW]? ?\d)", r"\1x", s)  # "30 xN 137" -> "30xN 137"
    s = re.sub(r",? (?:W ?A|O ?L|M ?B|P ?V)\.? ?\d+\s*$", "", s)  # trailing block references
    # feet and inches printed with a dash ("157-6", "25-1 1/2") -> the dotted form
    s = re.sub(r"(?<![\d.])(\d+)-(\d{1,2})(?=( \d/\d)?(?:[^\d/]|$))",
               lambda m: f"{m.group(1)}.{m.group(2)}" if int(m.group(2)) < 12 else m.group(0), s)
    # 1906 forms: "68-9 by 77-6", "112-6 on Mission by 125 on 22nd"
    s = re.sub(r"(\d) on [A-Za-z0-9 ]+? by (\d[\d. /]*?)(?: on [A-Za-z0-9 ]+)?$", r"\1x\2", s)
    s = re.sub(r"(\d) by (?=[NSEW]? ?\d)", r"\1x", s)
    s = s.replace(" x ", "x").replace(" X ", "x")
    # 1912 prints the side first: "E Folsom 225 N Ripley", "SE Nineteenth and Noe E 105xS 57",
    # "No. 3249 Folsom" -> the street-first forms below
    m = re.match(r"^No\.? (\d+[A-Z]?) ([A-Za-z].*)$", s)
    if m:
        s = f"{m.group(2)} No. {m.group(1)}"
    m = re.match(rf"^(N|S|E|W|NE|NW|SE|SW) (.+?),? ({FT}) (N|S|E|W|NE|NW|SE|SW) (.+)$", s)
    if m and not re.search(r"(?:^| )(?:and|&) ", m.group(2)):
        s = f"{m.group(2)} {m.group(1)} {m.group(3)} {m.group(4)} {m.group(5)}"
    # South of Market's diagonal grid names a corner by one point: "N Mission & 2d NE 112 x NW 160",
    # "N cor Mission & 2d", "E 3d & Sherwood pl SE 70 x NE 80" (corner.py tests a one-letter quad)
    m = re.match(r"^(N|S|E|W) (?:cor(?:ner)?\.? (?:of )?)?(.+?) (?:and|&) (.+?)(?:,? ((?:[NSEW]{1,2} )?\d.*))?$", s)
    if not m:
        m = re.match(r"^(NE|NW|SE|SW) (.+?) (?:and|&) (.+?)(?:,? ((?:[NSEW]{1,2} )?\d.*))?$", s)
    if m:
        s = f"{m.group(2)} and {m.group(3)} {m.group(1)}" + (f" {m.group(4)}" if m.group(4) else "")
    # a range of numbers: "Mission Nos. 1873-83" -> the first number
    m = re.match(r"^(.+?),? Nos\.? (\d+)(?:[-.&]| and |\s).*$", s, re.I)
    if m and not re.search(r"\bNos?\..*\bNos?\.", s):
        st = street(m.group(1))
        return {"mode": "number", "number": m.group(2), "street": st, "printed_street": m.group(1)} if st else {"mode": None, "why": "street not in EAS: " + m.group(1)}
    # numbered: "Union No. 430", "430 Union", "Union st No 430"
    m = re.match(r"^(.+?),? No\.? (\d+)([A-Z]?)$", s, re.I) or None
    if m:
        st = street(m.group(1))
        return {"mode": "number", "number": m.group(2), "street": st, "printed_street": m.group(1)} if st else {"mode": None, "why": "street not in EAS: " + m.group(1)}
    m = re.match(r"^(\d+)(?:-\d+)? ([A-Za-z].*)$", s)
    if m and not re.search(r"\b(N|S|E|W)\b \d", m.group(2)):
        st = street(m.group(2))
        return {"mode": "number", "number": m.group(1), "street": st, "printed_street": m.group(2)} if st else {"mode": None, "why": "street not in EAS: " + m.group(2)}
    # corner: "Hyde and Jackson NE 68.6x40" / "Hyde and Jackson, NE corner"
    m = re.match(r"^(.+?) (?:and|&) (.+?),? (NE|NW|SE|SW|N|S|E|W)(?: cor(?:ner)?\.?)?,?(?: (.*))?$", s, re.I)
    if m:
        a, b = street(m.group(1)), street(m.group(2))
        if not a or not b:
            return {"mode": None, "why": "street not in EAS: " + (m.group(1) if not a else m.group(2))}
        if re.search(r"\btherefrom\b|\bfrom (?:said )?cor", m.group(4) or "", re.I):
            # "NE Sacramento & Leavenworth 137-6 therefrom N 70 x E 20": a lot measured
            # along from the corner, not the corner lot (1907: 1202 Leavenworth)
            return {"mode": None, "why": "a lot measured from the corner; the direction of the offset is not printed"}
        lot = lotdims(m.group(4) or "")
        return {"mode": "corner", "a": a, "b": b, "quad": m.group(3).upper(), "lot": lot,
                "lot_printed": m.group(4)}
    # line: "Guerrero E 100 N 16th 25x100" ; "Pacific N 149.10 E Dupont E 20.5 1/2xN 100"
    m = re.match(rf"^(.+?),? (N|S|E|W|NE|NW|SE|SW) ({FT}) (N|S|E|W|NE|NW|SE|SW) (?:of )?(.+?)(?:,? ((?:[NSEW]{{1,2}} )?\d.*))?$", s, re.I)
    if m:
        a = street(m.group(1))
        b = street(m.group(5))
        if not a or not b:
            return {"mode": None, "why": "street not in EAS: " + (m.group(1) if not a else m.group(5))}
        off = feet(m.group(3))
        lot = lotdims(m.group(6) or "")
        return {"mode": "line", "a": a, "b": b, "side": m.group(2).upper(), "offset": off,
                "dir": m.group(4).upper(), "lot": lot, "lot_printed": m.group(6)}
    return {"mode": None, "why": "location form not parsed"}


def svn(p):
    """Howard Street south of 13th (the numbered streets 14th-26th, or a line
    measured south of 13th) is South Van Ness Avenue: renamed and renumbered in
    1909. Only the geometry carries over, never the number."""
    a, b = p["a"], p["b"]
    def south(bname):
        m = re.match(r"^(\d+)", bname or "")
        return bool(m) and int(m.group(1)) >= 14
    if a[0] == "HOWARD" and (south(b[0]) or (b[0] == "13TH" and p.get("dir") == "S")):
        p["a"] = ("SOUTH VAN NESS", "AVE", a[2], "Howard Street south of 13th is South Van Ness Avenue today")
    if b[0] == "HOWARD" and south(a[0]):
        p["b"] = ("SOUTH VAN NESS", "AVE", b[2], "Howard Street south of 13th is South Van Ness Avenue today")


def lotdims(t):
    t = (t or "").strip().rstrip(".")
    t = re.sub(r"\s+(WA|MB|PV|OL|SB|HB|O L|W A|M B)\.? ?\d+\s*$", "", t).strip()
    if not t:
        return None
    m = re.match(rf"^(?:([NSEW]{{1,2}}) )?({FT}) ?x ?(?:([NSEW]{{1,2}}) )?({FT})$", t, re.I)
    if not m:
        return None
    a, b = feet(m.group(2)), feet(m.group(4))
    if a is None or b is None:
        return None
    return [a, b]


def main():
    out = sys.argv[1]
    # Rows are keyed "leaf:item": the 1910 reel prints the same number twice
    # within a few weeks (on 8 August 1910 the count slipped back by 100), so
    # the printed number alone is not a key. Corrections go to the latest
    # earlier row with the same printed number.
    rows = {}
    corrections = []
    for p in sys.argv[2:]:
        for line in open(p):
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if d.get("_summary"):
                continue
            d["item"] = str(d["item"])
            if d.get("correction"):
                corrections.append(d)
                continue
            k = f'{d["leaf"]}:{d["item"]}'
            if k in rows:
                print("dup", k, file=sys.stderr)
            rows[k] = d
    for c in corrections:
        hits = sorted((int(d["leaf"]), k) for k, d in rows.items()
                      if d["item"] == c["item"] and int(d["leaf"]) <= int(c["leaf"]))
        if hits:
            old = rows[hits[-1][1]]
            for k, v in c.items():
                if v not in (None, [], "") and k not in ("leaf", "issue_date", "correction", "item"):
                    old[k] = v
            old.setdefault("corrected_by", []).append(f'{c["issue_date"]}-n{c["leaf"]}')
        else:
            print("correction of item outside batch", c["item"], file=sys.stderr)
    prev = None
    for it, d in sorted(rows.items(), key=rowkey):
        if d.get("architect") == "(owner)":
            d["architect"] = None
        if YEAR == 1908 and d["item"] in ("5516", "5557"):
            d["contractor"] = "(owner)"
        if not d.get("location") and prev and re.search(r"on above|above", (d.get("note") or "") + " " + (d.get("work") or ""), re.I):
            d["location"] = prev
            d["on_above"] = True
        if d.get("location"):
            prev = d["location"]
    batch = []
    for it, d in sorted(rows.items(), key=rowkey):
        p = parse(d.get("location"))
        d["parse"] = p
        alt = is_alteration(d.get("work") or "")
        d["alteration"] = alt
        if p["mode"] in ("line", "corner"):
            svn(p)
        if p["mode"] in ("line", "corner"):
            types_a = [p["a"][1]] if p["a"][1] else (["ST", "AVE"] if re.match(r"^\d", p["a"][0]) else [None])
            types_b = [p["b"][1]] if p["b"][1] else (["ST", "AVE"] if re.match(r"^\d", p["b"][0]) else [None])
            for ta in types_a:
                for tb in types_b:
                    line = {"id": f"{it}|{ta}|{tb}",
                            "a": p["a"][0] + (f" {ta}" if ta else ""),
                            "b": p["b"][0] + (f" {tb}" if tb else "")}
                    if alt:
                        line["built_by"] = YEAR
                    else:
                        # corner.py passes a roll year within two of this: YEAR-1 .. YEAR+3
                        line["year"] = YEAR + 1
                    if p["mode"] == "corner":
                        line["quad"] = p["quad"]
                    else:
                        line["dir"] = p["dir"]
                        line["side"] = p["side"]
                        if p["offset"] is not None:
                            line["offset"] = p["offset"]
                    if p.get("lot"):
                        line["lot"] = f"{lot_str(p['lot'][0])}x{lot_str(p['lot'][1])}"
                    st = storeys(d.get("work") or "")
                    if st:
                        line["stories"] = st
                    batch.append(line)
    json.dump(rows, open(f"{out}/rows.json", "w"), indent=1)
    with open(f"{out}/batch.jsonl", "w") as f:
        for b in batch:
            f.write(json.dumps(b) + "\n")
    from collections import Counter
    print(Counter(d["parse"]["mode"] for d in rows.values()))
    print(Counter(d["parse"].get("why") for d in rows.values() if not d["parse"]["mode"]))
    print(len(batch), "batch lines")


ALT = re.compile(r"\b(alter|alteration|alterations|addition|additions|repair|repairs|raise|raising|"
                 r"remodel|move|moving|reconstruct|rebuild|change|enlarg|convert|underpin|alter\.|"
                 r"add|adding|put in|new front|install)", re.I)


def rowkey(kv):
    """Sort rows by leaf, then printed number."""
    leaf, _, item = kv[0].partition(":")
    return (int(leaf or 0), int(re.sub(r"\D", "", item) or 0))


def is_alteration(w):
    return bool(ALT.search(w))


NUMW = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
        "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}


def storeys(w):
    m = re.search(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)[- ]stor", w, re.I)
    if not m:
        return None
    t = m.group(1).lower()
    return NUMW.get(t) or (int(t) if t.isdigit() else None)


if __name__ == "__main__":
    main()
