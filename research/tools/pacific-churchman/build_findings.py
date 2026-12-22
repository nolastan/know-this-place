"""Write research/findings/pacific-churchman/<batch>.json from the readers' facts.

usage: python3 -I build_findings.py FACTS_JSONL LEAVES_JSON OUT_JSON

FACTS_JSONL is the three readers' output (reader spec in the dossier), in
reader order; LEAVES_JSON maps a fact's index to the IA leaf its quote was
found on (hocr_searchtext + hocr_pageindex). The decisions — what was placed,
where, and why the rest was not — are the tables below, made by hand.
"""
import json, re, sys

RUN = "2026-12-21"
MONTHS = "january february march april may june july august september october november december".split()

def issue_date(iid):
    m = re.search(r"_(19\d\d)-(\d\d)_", iid)
    if m:
        return f"{m.group(1)}-{m.group(2)}", f"{MONTHS[int(m.group(2))-1].title()} {m.group(1)}"
    m = re.search(r"_([a-z-]+?)-(19\d\d)_\d+_", iid)
    ms = [w for w in m.group(1).split("-") if w in MONTHS]
    return f"{m.group(2)}-{MONTHS.index(ms[0])+1:02d}", "–".join(w.title() for w in ms) + f" {m.group(2)}"

def volno(iid):
    m = re.search(r"_(\d+)_(\d+(?:-\d+)?)$", iid)
    return (m.group(1), m.group(2)) if m else ("", "")

G = "/san-francisco/nob-hill/california-street/1100/", "0246001", "1100 CALIFORNIA ST"
INC = "/san-francisco/sunset-parkside/29th-avenue/1750/", "2021025", "1750 29TH AVE"
SJ = "/san-francisco/inner-richmond/california-street/4614/", "1368049", "4614 CALIFORNIA ST"
SP = "/san-francisco/outer-richmond/29th-avenue/420/", "1460040", "420 29TH AVE"
AS = "/san-francisco/haight-ashbury/waller-street/1350/", "1244011", "1350 WALLER ST"
SM = "/san-francisco/marina/union-street/2325/", "0538022", "2325 UNION ST"
HI = "/san-francisco/mission/fair-oaks-street/455/", "6533027", "455 FAIR OAKS ST"
SF = "/san-francisco/west-of-twin-peaks/san-fernando-way/301/", "3257017", "399 SAN FERNANDO WAY"
SC = "/san-francisco/western-addition/turk-boulevard/2097/", "1151025", "2097 TURK BLVD"
CK = "/san-francisco/south-of-market/natoma-street/705/", "3728007", "705 NATOMA ST"
GS = "/san-francisco/mission/potrero-avenue/1290/", "4265028", "1290 POTRERO AVE"
CC = "/san-francisco/pacific-heights/pierce-street/2140/", "0631027", "2140 PIERCE ST"
OL = "/san-francisco/marina/lombard-street/2770/", "0933010", "2770 LOMBARD ST"

BYNAME = "Placed by name: the record names the institution, not a street number; the parcel is the one EAS and the assessor give that institution's building, whose roll year fits the date."
# idx: (target, date, precision, kind, description, method)
PUB = {
 21: (G, "1910", "year", "construction", "The cornerstone of Grace Cathedral was laid.", BYNAME),
 83: (G, "1914-01", "month", "construction", "The cathedral's first part, its crypt, was finished and opened for worship.", BYNAME),
 84: (G, "1929-06", "month", "construction", "Ground was broken for the cathedral's apse and crossing, built as the diocese's memorial to Bishop William Ford Nichols.", BYNAME),
 88: (G, "1931", "year", "alteration", "The crypt was remodelled into a chapel and assembly rooms.", BYNAME),
 123: (G, "1942-01", "month", "alteration", "The crypt, until then a storeroom, was cleared for wartime emergency use, and contractors gave the materials and carpenters for a large ramp into it from California Street through an opening meant for a crypt window.", BYNAME),
 133: (G, "1946", "year", "artwork", "Jan Henryk de Rosen finished his mural The Nativity in the cathedral's new Chapel of the Nativity.", BYNAME),
 42: (G, "1960-09", "month", "contract", "The architectural contract for completing the cathedral was signed, with building to start in the spring; about $1.9 million of an estimated $3 million had been raised.", BYNAME),
 46: (G, "1961", "year", "move", "The Wayside Chapel of Saint Francis, a one-room frame building seating twelve, was lifted and moved to a new site on the close to clear the way for the cathedral's completion.", BYNAME),
 47: (INC, "1958-06-20", "day", "construction", "Ground was broken for the new Church of the Incarnation.", "The record gives 29th Avenue and Noriega; the parish's 1959 dedication report gives 1746 29th Avenue, which EAS files on a 1938 house next door (2021026). The church-class parcel at the corner, built 1958 by the roll, is 1750 (2021025), whose 1964 assessor photograph shows the Incarnation church; placed there by hand."),
 29: (INC, "1959-03-08", "day", "opening", "The new Church of the Incarnation was dedicated, the first new Episcopal church built in the city in more than twenty years. Arnold Constable designed it to seat over 400, with the parish hall directly beneath the nave.", "Printed 1746 29th Avenue, near Noriega; EAS puts 1746 on the 1938 house next door (2021026). The church is 1750 (2021025): church class, built 1958 by the roll, and the Incarnation church in its 1964 assessor photograph. Placed by hand."),
 94: (SJ, "1924-02-10", "day", "opening", "St. James' Church was dedicated, with a memorial chapel and memorial windows.", "The record places the church on California Street between Eighth and Ninth Avenues; EAS 4614-4630 California is the St. James parcel (1368049), church class, built 1923 by the roll, with the 1923 permit for St. James Mission's frame church already on its page. Placed by name."),
 166: (SJ, "1952-11-16", "day", "alteration", "A new parish house, made by remodelling an existing building, was dedicated; it held eight classrooms and a ground-floor meeting room.", BYNAME),
 3: (SJ, "1956-11-04", "day", "alteration", "The redecorated sanctuary and chancel and a pre-school chapel were dedicated; oak panelling replaced the sanctuary's white tile, and an oak reredos was set behind the original altar.", BYNAME),
 92: (SP, "1913-08-24", "day", "site history", "The cornerstone of St. Peter's brick church was laid.", "Twenty-ninth Avenue between Geary and Clement, the St. Peter's parcel (1460040), whose page carries the 1913 church; the church came down for the 2011 building, so it goes in as site history. Placed by name."),
 176: (SP, "1922-08", "month", "site history", "A small chapel attached to St. Peter's Church was consecrated.", "Clement and 29th Avenue: the St. Peter's parcel (1460040); the church is gone, so site history. Placed by name."),
 97: (AS, "1932", "year", "construction", "All Saints' finished a new parish house, already filled by its church school.", BYNAME),
 135: (SM, "1947-11-16", "day", "construction", "Ground was broken for a new parish house directly behind the church.", BYNAME),
 146: (SM, "1948-12", "month", "construction", "The new parish house was in use.", BYNAME),
 54: (SM, "1958", "year", "artwork", "A new altar by the artist and architect Ellsworth Johnson was dedicated in Holy Week.", BYNAME),
 208: (HI, "1927", "year", "alteration", "The parish house was being enlarged and all the parish buildings renovated.", BYNAME),
 145: (HI, "1949", "circa", "alteration", "Over several years to 1949 most of the foundations were rebuilt and the buildings remodelled and modernised, largely by volunteer labour, at a cost of about $18,000.", BYNAME),
 213: (SF, "1929-02", "month", "construction", "St. Francis Mission's new church in St. Francis Wood was nearly ready for services.", "St. Francis Wood; the parish's own 1941 report puts it at Ocean Avenue and San Fernando Way. The St. Francis parcel there is 3257017 (301-399 San Fernando Way), church class, built 1928 by the roll. Placed by name."),
 118: (SF, "1939-12", "month", "design", "Arnold Constable was engaged to design a two-storey parish community house, estimated at about $35,000.", "Ocean Avenue and San Fernando Way: the St. Francis parcel 3257017. Placed by name."),
 121: (SF, "1941-03", "month", "construction", "The new parish house was completed.", "The next issue places the new parish house at Ocean Avenue and San Fernando Way: parcel 3257017. Placed by name."),
 41: (SC, "1960-03-27", "day", "construction", "Ground was broken for the new St. Cyprian's Episcopal Church, designed by Francis Arnold Constable, with a parish hall divided by sliding partitions, a kitchen and a nave seating 306.", "Corner of Turk and Lyon; corner.py TURK LYON --year 1960 lists 2097 Turk Boulevard (1151025), church class, built 1960 by the roll, the only parcel at the corner of that year. Page seeded."),
 124: (CK, "1942-04", "month", "site history", "Canon Kip Community House moved here from 246 Second Street, into its new home at the corner of Eighth and Natoma.", "Corner of Eighth and Natoma; 705 Natoma (3728007) is the Canon Kip Community House parcel at that corner, its page already naming it; the building of the time was demolished in 1992, so site history. Placed by name."),
 214: (GS, "1924-06", "month", "site history", "Lewis P. Hobart designed the new Good Samaritan Church, seating 300; its cornerstone was set to be laid on 8 June.", "The parish's 1927 history puts its buildings at Potrero Avenue and 25th Street; 1290 Potrero (4265028) is the Good Samaritan parcel (assessor photograph of 1951) and the church there was demolished after 1994, so site history. Placed by name."),
 192: (GS, "1924-10-19", "day", "site history", "The new Church of the Good Samaritan opened.", "1290 Potrero (4265028), the Good Samaritan parcel; church since demolished. Placed by name."),
 197: (GS, "1926-01-24", "day", "site history", "The Good Samaritan Mission's new church was consecrated.", "1290 Potrero (4265028), the Good Samaritan parcel; church since demolished. Placed by name."),
 163: (CC, "1952-10-19", "day", "opening", "Christ Church, the Japanese Episcopal mission, moved here from Buchanan Street, into an older building completely renovated, and set its dedication for 19 October.", "Corner of Pierce and Clay; corner.py PIERCE CLAY lists 2140-2142 Pierce (0631027) as the one church-class parcel at the corner. Placed by hand."),
 202: (OL, "1927-04-20", "day", "event", "The new chapel of the Protestant Episcopal Old Ladies' Home was consecrated.", "Printed 2770 Lyon Street; EAS 2770 Lyon is a 1967 house (0948026). The home's building is 2770 Lombard at the Lyon corner (0933010): its page carries the 1926 permit for a reinforced-concrete old people's home and a 1938 note naming the Protestant Episcopal Old Ladies' Home. Placed by hand on the institution."),
}
# conflicts published in a page's unknowns
CONFLICT = {
 115: (G, "1911", "year", "construction", "Gibbs Hall, the Church Divinity School's building on the close, was completed.", BYNAME,
       "Gibbs Hall, the Cathedral House, is dated 1911 in one account and 1912 in another."),
 57: (CK, "1932", "year", "site history", "The Canon Kip mission moved to Eighth and Natoma Streets.", BYNAME,
       "One account dates Canon Kip Community House's move to Eighth and Natoma to 1932, another to April 1942."),
}
FOLD = {34: 29, 32: 29, 30: 29, 44: 42, 43: 42, 45: 46, 48: 47, 4: 3, 167: 166, 168: 166, 215: 214, 191: 192, 194: 192, 189: 94, 190: 94, 95: 94, 100: 94, 122: 121, 165: 163, 164: 163, 1: 0, 2: 0, 14: 13, 15: 13, 33: 31, 39: 40, 50: 21, 81: 21, 99: 21, 138: 21, 200: 21}

REASONS = [
 ("rejected", "The text does not establish that this building is in San Francisco; the diocese has parishes of the same name elsewhere.", "UNSURE"),
 ("unresolved", "A predecessor building or site with no page: the institution later moved or rebuilt, and the record gives no number that survives in EAS.", [13,16,17,18,19,20,23,24,26,27,28,31,55,56,62,63,65,66,67,68,69,70,85,104,105,106,107,108,110,111,113,116,125,126,127,128,129,130,148,149,150,151,152,153,155,160,169,170,171,172,175,177,178,179,180,181,184,185,187,193,195,196,198,199,201,203,204,205,206,207,93,40]),
 ("unresolved", "A rectory or other house: a private dwelling now, and its church tenure adds nothing about the building that a page should carry.", [6,19,77,78,120,131,159,173]),
 ("rejected", "An announcement, plan or schedule with no later report confirming the event.", [35,103,112,114,117,136,137,186,53,161]),
 ("rejected", "Undated or too general to place on a timeline (a sum spent over years, an improvement with no date, a mention in passing).", [0,5,7,11,58,64,73,76,87,96,102,109,119,134,147,154,188,209,210,211,212,82,86,89,91,101,132,144,71,72,75,9,10,12,8,37]),
]
REPEAT = {22: "Grace Cathedral's Hobart design and the 1928 start are on the page already.", 25: "The Founders' Crypt is on the page already (1914).", 36: "Hobart's authorship is on the page already.", 49: "The 1906 fire is on the page already.", 51: "Hobart's authorship is on the page already.", 52: "The page already carries the cathedral's construction from 1928 and the 1932 nave contract.", 59: "Gibbs Hall is on the page; Hobart's authorship of it is not stated for this building in the record.", 60: "Hobart's authorship of the cathedral is on the page already.", 61: "St. Luke's Hospital's 1912 building is gone; no page.", 74: "Hobart's authorship is on the page already.", 79: "The 1928 start of construction is on the page already.", 80: "Hobart is on the page already.", 90: "The 1892 cornerstone is on the page already.", 98: "The page already carries the 1932 contract.", 139: "The crypt's 1914 opening is taken from the 1930 report.", 140: "The Chapel of Grace and the 1928 start are on the page already.", 141: "The 1932 contract is on the page already.", 142: "Hobart and the cathedral's design are on the page already.", 174: "A. Page Brown is on the page already.", 182: "The 1892 cornerstone is on the page already.", 183: "Page Brown is on the page already.", 156: "The 1949 refacing is on the page already.", 157: "The 1949 refacing is on the page already.", 158: "The page carries the church's construction already.", 162: "The 1952 parish house is on the page already.", 143: "The cost is left out; the ground-breaking and completion carry the parish house.", 38: "An anniversary ceremony, not a building event.", 40: "An anniversary ceremony, not a building event.", 31: "Predecessor building, sold."}

def main(facts, leaves, out):
    L = [json.loads(l) for l in open(facts)]
    lv = {int(k): v for k, v in json.load(open(leaves)).items()}
    groups = {}
    for status, note, idxs in REASONS:
        if idxs == "UNSURE":
            continue
        for i in idxs:
            groups.setdefault(i, (status, note))
    F = []
    for i, x in enumerate(L):
        ym, mon = issue_date(x["issue"])
        vol, no = volno(x["issue"])
        leaf = lv.get(i)
        url = f"https://archive.org/details/{x['issue']}" + (f"/page/n{leaf}" if isinstance(leaf, int) else "")
        cit = {"label": f"The Pacific Churchman, {mon}" + (f" (vol. {vol}, no. {no})" if vol else ""),
               "url": url, "corpus_path": f"research/corpora/pacific-churchman/{x['issue']}_djvu.txt",
               "locator": (f"leaf n{leaf}, " if isinstance(leaf, int) else "") + f"paragraph {x['para']} of the issue's OCR"}
        e = {"id": f"pacific-churchman-1910-1969-{i+1:04d}", "date": ym, "date_precision": "month",
             "kind": x["event"], "address_as_written": x.get("address_as_printed") or x["church"],
             "description": x["summary"], "extra": {"church_as_printed": x["church"], "issue": x["issue"]},
             "citation": cit, "raw": {"text": x["quote"]}, "confidence": "medium"}
        for k in ("architect", "builder", "artist", "cost", "date_as_printed"):
            if x.get(k):
                e["extra"][k] = x[k]
        spec = PUB.get(i) or (CONFLICT.get(i)[:6] if i in CONFLICT else None)
        if spec:
            (path, apn, eas), date, prec, kind, desc, method = spec
            e.update(date=date, date_precision=prec, kind=kind, description=desc, confidence="high")
            e["extra"]["record_date"] = ym[:4]
            e["resolution"] = {"status": "resolved", "apn": apn, "path": path, "eas_address": eas,
                               "method": method, "checked_on": RUN, "by_hand": True}
            e["publish"] = {"status": "published", "pr": "TBD"}
            if i in CONFLICT:
                e["conflict"] = CONFLICT[i][6]
                e["publish"]["note"] = "Published as a conflict in the page's unknowns."
        elif i in FOLD:
            e["resolution"] = {"status": "rejected", "checked_on": RUN,
                               "note": f"Same fact as pacific-churchman-1910-1969-{FOLD[i]+1:04d} (a repeat window or the same issue's second telling); folded into it."}
        elif x.get("sf") == "unsure" and i not in groups:
            e["resolution"] = {"status": "rejected", "checked_on": RUN, "note": REASONS[0][1]}
        elif i in REPEAT:
            e["resolution"] = {"status": "rejected", "checked_on": RUN, "note": REPEAT[i]}
        elif i in groups:
            st, note = groups[i]
            e["resolution"] = {"status": st, "checked_on": RUN, "note": note}
        else:
            raise SystemExit(f"no decision for fact {i}: {x['summary']}")
        F.append(e)
    doc = {"source_id": "pacific-churchman", "batch": "pacific-churchman-1910-1969", "read_on": RUN,
           "notes": "The Pacific Churchman, monthly of the Episcopal Diocese of California, every issue on the Internet Archive (1910-1969). Screened by research/tools/pacific-churchman/screen.py for San Francisco Episcopal churches and institutions near a building word; the windows read by three readers to one spec; every placement made by hand on the institution's own parcel. Private people (clergy, donors, parishioners, officers' home addresses) left out.",
           "coverage": {"unit": "issues", "examined": 496,
                        "mentions": len(L),
                        "remaining": "Nothing unread in the 496 items; a reader could re-screen with a wider name list (missions not in NAMES) for the few windows the screen may have missed.",
                        "note": "496 items (489 issues and 7 annual indexes), 54 MB of OCR -> 467 screen windows -> 216 candidate facts -> 33 placed on 13 pages (1 seeded), 2 of them as conflicts stated in the page's unknowns; the rest predecessor sites, other cities, repeats of the pages, announcements or undated."},
           "findings": F}
    json.dump(doc, open(out, "w"), indent=1, ensure_ascii=False)
    print(len(F), "findings;", sum(1 for f in F if f["resolution"]["status"] == "resolved"), "resolved")

if __name__ == "__main__":
    main(*sys.argv[1:4])
