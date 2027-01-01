#!/usr/bin/env python3
"""Write the trade-permit findings (batch `trades-1910-1925`) from trades.py's rows.

    python3 research/tools/sf-municipal-record/trades.py research/corpora/sf-municipal-record > rows.jsonl
    python3 research/tools/sf-municipal-record/mk_trades.py rows.jsonl > research/findings/sf-municipal-record/trades-1910-1925.json

SITES is the hand-curated list: one entry per site and trade, the earliest
grant on final passage, read against the row's text. A permittee who is a
person is never named (`firm: None`); a firm is. `num` entries go through
resolve_eas.py; `corner`/`offset` entries go through corner.py --batch.
"""
import json, re, sys

ITEM_URL = "https://archive.org/details/{}"
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

# (row match, date of the granting issue, trade, firm or None, where)
# where: ("num", number, range-or-None, street_name, street_type)
#        ("corner", quad, a, b)    ("offset", side, a, b, feet, dir)
#        ("none", why)
SITES = [
    ("-2058 Market", "1910-06-30", "cabinet shop", None, ("num", "2056", "2056-2058", "MARKET", "ST")),
    ("Fleming & Boyson", "1911-06-15", "cleaning and dyeing works", "Fleming & Boyson", ("num", "2190", None, "MARKET", "ST")),
    ("2218 Polk", "1911-10-05", "cleaning and dyeing works", None, ("num", "2218", None, "POLK", "ST")),
    ("Army street west of Shotwell", "1911-10-05", "cleaning and dyeing works", None, ("none", "a block face with no offset (south side of Army west of Shotwell)")),
    ("Twenty-sixth and Twenty-seventh", "1911-10-05", "cleaning and dyeing works", None, ("none", "a block face with no offset (Geary between 26th and 27th avenues)")),
    ("619 France", "1911-11-23", "cleaning and dyeing works", None, ("num", "619", None, "FRANCE", "AVE")),
    ("520 Jessie", "1911-11-30", "cabinet shop", None, ("num", "520", None, "JESSIE", "ST")),
    ("325-27 Church", "1912-02-29", "cabinet shop", None, ("num", "325", "325-327", "CHURCH", "ST")),
    ("Store Equipment Company", "1913-01-02", "cabinet shop", "Store Equipment Company", ("num", "564", None, "JESSIE", "ST")),
    ("1326 York", "1913-01-23", "cleaning and dyeing works", None, ("num", "1326", None, "YORK", "ST")),
    ("Springdale", "1913-04-10", "cleaning and dyeing works", None, ("none", "Springdale street is not in EAS, and the offset (756 ft 6 in west of Mission) is longer than a block")),
    ("T. H. Meek Company, a corporation", "1913-06-12", "woodworking shop", "T. H. Meek Company", ("offset", "S", "STEVENSON", "07TH ST", 330, "W")),
    ("Fred T", "1913-06-19", "cabinet shop", "Fred Titt & Son", ("num", "1277", None, "HOWARD", "ST")),
    ("Hooper and Eighth", "1913-06-26", "planing mill", None, ("corner", "NW", "HOOPER", "08TH ST")),
    ("cleaning works, at 68 Julian", "1913-10-30", "cleaning and dyeing works", None, ("num", "68", None, "JULIAN", "AVE")),
    ("Morris K. Davis", "1914-01-01", "cupola furnace for melting iron", "Morris K. Davis Machine Works", ("num", "400", None, "07TH", "ST")),
    ("Rubonis", "1914-02-12", "cabinet shop", "D. Rubonis & Co.", ("num", "729", None, "FOLSOM", "ST")),
    ("464-468 Jessie", "1914-03-26", "cabinet shop", None, ("num", "464", "464-468", "JESSIE", "ST")),
    ("Scott street", "1914-08-27", "cleaning and dyeing works", None, ("num", "1106", None, "SCOTT", "ST")),
    ("Army and Harrison", "1914-12-17", "woodworking shop", None, ("corner", "SW", "ARMY", "HARRISON")),
    ("Brandlein", "1915-11-25", "cabinet shop", "R. Brandlein & Co.", ("num", "381", None, "10TH", "ST")),
    ("T. H. Meek Company, at 631 Jessie", "1916-04-27", "cabinet shop", "T. H. Meek Company", ("num", "631", None, "JESSIE", "ST")),
    ("555-561 Arguello", "1916-06-15", "cleaning and dyeing works", "California Dyeing and Cleaning Works", ("num", "555", "555-561", "ARGUELLO", "BLVD")),
    ("1062 Folsom", "1916-06-15", "furnace", "M. Levin & Sons", ("num", "1062", None, "FOLSOM", "ST")),
    ("Berlin Cleaning", "1917-02-22", "cleaning and dyeing works", "Berlin Cleaning and Dyeing Works", ("offset", "E", "FILLMORE", "CHESTNUT", 62.5, "S")),
    ("City French", "1917-10-11", "cleaning and dyeing works", "City French Cleaning and Dyeing Works", ("num", "3034", None, "17TH", "ST")),
    ("Sonnenschein", "1917-12-20", "cabinet shop", "Sonnenschein Bros.", ("num", "718", None, "NATOMA", "ST")),
    ("National Smelting Corp.", "1918-01-10", "furnace", "National Smelting Corporation", ("num", "554", None, "BRYANT", "ST")),
    ("Hewitt", "1918-04-04", "furnace for melting white metals", "The Hewitt Company", ("num", "141", None, "CLARA", "ST")),
    ("759 McAllister", "1918-04-25", "cabinet shop", None, ("num", "759", None, "MCALLISTER", "ST")),
    ("47 Mission", "1918-06-20", "cleaning and dyeing works", None, ("num", "3447", None, "MISSION", "ST")),
    ("Louisa alley", "1918-07-11", "cupola furnace", "C. F. Braun & Co.", ("none", "Louisa alley is not in EAS")),
    ("John F. Snow Cleaning", "1918-08-08", "cleaning and dyeing works", "John F. Snow Cleaning and Dyeing Works", ("corner", "NW", "15TH ST", "JULIAN")),
    ("Alice and Shipley", "1918-08-29", "cupola furnace", "C. F. Braun & Co.", ("none", "Alice street is not in EAS (later Lapu Lapu)")),
    ("4587 Mission", "1919-02-27", "cleaning and dyeing works", None, ("num", "4587", None, "MISSION", "ST")),
    ("Natoma street, to be used", "1919-10-02", "furnace for melting brass", None, ("none", "the street number prints 'S3', a digit the scan lost")),
    ("Stellwagen", "1920-02-26", "woodworking shop", "Stellwagen & Co.", ("num", "907", "907-909", "GOLDEN GATE", "AVE")),
    ("Freeman Art", "1920-04-29", "woodworking shop", "Freeman Art Co.", ("num", "562", None, "EDDY", "ST")),
    ("Wheel Co.", "1920-06-10", "woodworking shop", "San Francisco Wheel Co.", ("none", "a corner with no quadrant (Fulton and Gough)")),
    ("Melodiola", "1920-07-15", "woodworking shop", "Melodiola Manufacturing Co.", ("num", "516", None, "WASHINGTON", "ST")),
    ("Clancy", "1920-08-12", "woodworking shop", "Clancy & Sons", ("none", "a corner with no quadrant (Clara and Hurlbert alley)")),
    ("Eighth and Clementina", "1920-10-28", "cleaning and dyeing works", "California Cleaning and Dyeing Works", ("corner", "NW", "08TH ST", "CLEMENTINA")),
    ("735 Folsom", "1921-04-14", "cleaning and dyeing works", "California Dyeing and Cleaning Works", ("num", "735", None, "FOLSOM", "ST")),
    ("110 feet east of Gough", "1921-11-10", "cleaning and dyeing works", None, ("offset", "N", "GROVE", "GOUGH", 110, "E")),
    ("Jefferson and Leavenworth", "1921-11-24", "cupola furnace for smelting iron", None, ("corner", "SE", "JEFFERSON", "LEAVENWORTH")),
    ("California Convertible", "1922-01-19", "woodworking shop", "California Convertible Auto Top Co.", ("num", "675", None, "GOLDEN GATE", "AVE")),
    ("M. Levin & Son, at 2201", "1922-01-26", "furnace for melting metals", "M. Levin & Son", ("num", "2201", "2201-2227", "03RD", "ST")),
    ("159 Fourteenth", "1922-01-26", "furnace for melting brass", None, ("num", "159", None, "14TH", "ST")),
    ("Mendelson", "1922-09-21", "cupola furnace for melting metals", "Mendelson Iron & Metal Co.", ("num", "618", None, "TOWNSEND", "ST")),
    ("Anderson Bros", "1922-12-07", "planing mill", "Anderson Bros. Planing Mill", ("corner", "NE", "QUINT", "BURKE")),
    ("33 Texas", "1922-12-07", "four metal-smelting furnaces", "National Smelting Company", ("num", "33", None, "TEXAS", "ST")),
    ("Beronio", "1923-01-11", "planing mill", "Beronio Lumber Co.", ("offset", "S", "BEACH", "POWELL", 200, "E")),
    ("44-46 Co", "1923-01-11", "cleaning and dyeing works", None, ("num", "44", "44-46", "COLLINGWOOD", "ST")),
    ("Oak Grove", "1923-03-15", "cabinet shop", None, ("num", "70", None, "OAK GROVE", "ST")),
    ("Electric Smelting", "1923-05-03", "furnaces for melting metals", "Electric Smelting Corporation", ("num", "450", None, "MAIN", "ST")),
    ("Latham", "1923-05-03", "woodworking shop", "A. J. Latham Mfg. Co.", ("num", "479", None, "BRYANT", "ST")),
    ("Nugent-Covey", "1923-05-03", "woodworking shop", "Nugent-Covey Wagon Co.", ("num", "53", "53-55", "DUBOCE", "AVE")),
    ("Reinhart", "1923-08-23", "planing mill", "Reinhart Lumber and Planing Mill Company", ("corner", "SE", "BARNEVELD", "JERROLD")),
    ("Cleveland streets", "1923-10-04", "two furnaces for melting metals", None, ("corner", "NE", "SHERMAN", "CLEVELAND")),
    ("Hart & Burm", "1923-10-25", "planing mill", "Hart & Burmeister", ("corner", "NW", "JERROLD", "NAPOLEON")),
    ("Magnolia", "1924-03-06", "furnace for casting babbitt metal", "Magnolia Metal Co.", ("num", "431", None, "BRYANT", "ST")),
    ("Schulte", "1924-03-13", "cabinet shop", "H. Schulte & Son", ("num", "49", None, "RODGERS", "ST")),
    ("Great Western", "1924-06-19", "cupola furnace", "Great Western Smelting and Refining Co.", ("none", "the granted entry breaks off after the firm's name; the location (Spear to Steuart) is in the earlier list only and names no number")),
    ("Washburn", "1924-06-19", "cabinet shop", None, ("num", "10", None, "WASHBURN", "ST")),
    ("Stillman", "1924-12-25", "cabinet shop", None, ("num", "141", None, "STILLMAN", "ST")),
    ("80 feet north of Fifteenth", "1925-03-26", "cabinet shop", None, ("offset", "E", "MISSION", "15TH ST", 80, "N")),
    ("Independent Parisian", "1925-11-19", "cleaning and dyeing works", "Independent Parisian Works", ("corner", "SW", "FOLSOM", "ERIE")),
    ("Liberty D. & C.", "1925-12-10", "cleaning and dyeing works", "Liberty Dyeing and Cleaning Works", ("none", "the offset (137 ft west of Larkin) names no side of North Point street")),
]


def label(date):
    y, m, d = date.split("-")
    return f"{MONTHS[int(m)-1]} {int(d)}, {y}"


def main():
    rows = [json.loads(l) for l in open(sys.argv[1])]
    out = []
    for n, (pat, date, trade, firm, where) in enumerate(SITES, 1):
        cands = [r for r in rows if pat in r["text"] and r["stage"] == "granted" and r["date"] == date]
        if not cands:
            sys.exit(f"no granted row for {pat!r} on {date}")
        r = cands[0]
        item = r["file"][:-4]
        bare = firm and (firm.startswith("The ") or re.search(r"(& (Co\.|Sons?|Burmeister|Boyson)|Bros\.)$", firm))
        who = (firm if bare else f"the {firm}") + " " if firm else ""
        if any(w in trade for w in ("shop", "mill", "works")):
            what = f"to run a {trade}"
        elif trade.split()[0] in ("two", "four") or trade.split()[0].endswith("s"):
            what = f"for {trade}"
        else:
            what = f"for a {trade}"
        desc = f"The Board of Supervisors granted {who}a permit {what} here."
        f = {
            "id": f"trades-1910-1925-{n:04d}",
            "date": date,
            "date_precision": "day",
            "kind": "occupancy",
            "address_as_written": r["text"].split(" wherein")[0].split(", with permission")[0].strip(" .;"),
            "extra": {"permit": trade, "firm": firm, "issue": date, "item": item, "line": r["line"],
                      "record_date": date[:4]},
            "citation": {
                "label": f"Municipal Record (San Francisco), {label(date)}",
                "url": ITEM_URL.format(item),
                "corpus_path": f"research/corpora/sf-municipal-record/{r['file']}",
                "locator": f"issue of {label(date)}, Supervisors' permits granted on final passage ({r['kind']})",
            },
            "raw": {"text": r["text"][:200]},
            "confidence": "medium",
            "description": desc,
        }
        text = r["text"][:200]
        if firm is None:
            # the permittee is a person: kept out of every field, from the address on
            m = re.search(r"\b(at|on|No\.|east side|west side|north side|south side|to conduct)\s.*", text)
            text = m.group(0) if m else text.split(", ", 1)[-1]
        else:
            # a firm's officer or proprietor in brackets, or named before the firm, is dropped too
            text = re.sub(r"^[^,(]*\((?=[^)]*(Works|Co\.|Company))([^)]*)\)", lambda m: m.group(2), text)
            text = re.sub(r"\s*\([^)]*(president|Freeman)[^)]*\)", "", text)
        f["raw"]["text"] = text
        f["address_as_written"] = text.split(" wherein")[0].split(", with permission")[0].split(" where a ")[0].strip(" .;,")
        kind = where[0]
        if kind == "num":
            _, num, rng, street, typ = where
            f["street_number"], f["street_name"], f["street_type"] = num, street, typ
            if rng:
                f["extra"]["address_range_as_recorded"] = rng
            f["resolution"] = {"status": "unresolved", "note": "to resolve"}
        elif kind == "corner":
            _, quad, a, b = where
            f["extra"]["corner"] = {"quad": quad, "a": a, "b": b}
            f["resolution"] = {"status": "unresolved", "note": "corner: to place with corner.py"}
        elif kind == "offset":
            _, side, a, b, feet, d = where
            f["extra"]["offset"] = {"side": side, "a": a, "b": b, "feet": feet, "dir": d}
            f["resolution"] = {"status": "unresolved", "note": "offset: to place with corner.py"}
        else:
            f["resolution"] = {"status": "unresolved", "note": f"Not placed: {where[1]}."}
        out.append(f)
    doc = {
        "source_id": "sf-municipal-record",
        "batch": "trades-1910-1925",
        "read_on": "2026-12-26",
        "notes": ("The Supervisors' trade permits on final passage, 1908-1925: every entry under a Cabinet Shop, "
                  "Planing Mill, Wood Working Shop, Furnace, Cupola Furnace or Dyeing and Cleaning Works heading in "
                  "the weekly's permit lists (trades.py), read by hand into one finding per site and trade at the "
                  "earliest grant (mk_trades.py), placed by resolve_eas.py and corner.py, and kept only where the "
                  "roll dates today's building no later than the permit (place_trades.py). Spur-track grants were "
                  "read and left: each crosses a street to a block, not a parcel. People who held a permit are "
                  "never named, in any field; firms are."),
        "coverage": {"unit": "volumes", "examined": 18, "mentions": len(out),
                     "remaining": ("Grants whose kind heading the OCR broke beyond the patterns in trades.py; the "
                                   "spur-track grants; the Board of Public Works and Board of Education digests."),
                     "note": ("254 entries under the six headings in 18 volumes, 90 of them in a final-passage "
                              "list (9 spur tracks). Scripts research/tools/sf-municipal-record/trades.py, "
                              "mk_trades.py, place_trades.py, pub_trades.py.")},
        "findings": out,
    }
    json.dump(doc, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
