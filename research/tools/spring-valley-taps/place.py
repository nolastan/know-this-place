#!/usr/bin/env python3
"""Place a tap-record batch: the EAS join from resolve_eas.py, then the tap's own test.

    python3 research/tools/spring-valley-taps/place.py research/findings/spring-valley-taps/<batch>.json [--write]

resolve_eas.py refuses every pre-1910 number on the join alone, rightly. The tap
ledgers carry their own evidence that their numbers are today's, so the test is
made per street and per parcel here instead of by the guard:

* per street, in STREET_EVIDENCE: the ledger's numbers checked against parcels
  whose standing building the roll or another published source dates to the
  tap (a row of five houses the roll dates 1901, tapped April-October 1901 at
  exactly those numbers). Where the ledger corrects a number, the struck old
  one sits under the new; the new one is what is taken.
* per parcel, the roll's year built against the tap year:
    - within 3 years either way             -> resolved (the tap is the building's)
    - roll 1900 (the roll's placeholder for "before 1900-ish") and tap earlier
                                              -> resolved, with the gap stated as a conflict
    - roll later than tap + 3, not 1900     -> rejected: the tap served a building since replaced
    - tap later than roll + 3               -> resolved (a first connection to a standing house)
A low-confidence reading stays unresolved whatever the join says.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import resolve_eas as R

# street -> [(lowest number, highest number, the proof)]. Only the number ranges
# proven are taken: Liberty Street's 400 block was renumbered in 1907-09 (the
# ledger strikes 439 for 459, 467 for 477, 435 for 455 in October 1907), so a
# street's proof does not extend past the blocks it was made on.
STREET_EVIDENCE = {
    "NOE": [(1, 1999,
            "Noe Street's ledger numbers are today's: the five taps of April-October 1901 at "
            "460-2, 464, 468, 472 and 476 Noe land on the five parcels the roll dates to 1901; "
            "the corrected number 431-3 (tapped March 1886) is the parcel the roll dates to 1885; "
            "57 Noe, tapped August 1895, is where the Call reported a cottage contract on 15 July 1895; "
            "235-9 Noe, tapped April 1905, is where Building and Industrial News reported a flats "
            "contract on 20 February 1905.")],
    "LIBERTY": [(1, 199,
            "Liberty Street's ledger numbers below 200 are today's: the taps at 58 (December 1876), "
            "70 (November 1871), 76 (November 1878), 109 (August 1870), 111 (October 1871) and "
            "168-70 (September 1871) fall on the houses the Liberty Hill National Register district "
            "dates to 1876, 1872, 1876, 1869, 1871 and 1871, under the same first owners' names."),
                (500, 599,
            "Liberty Street's ledger numbers in the 500 block are today's: the run of taps from "
            "March 1897 to August 1898 at 526-579 falls on the row of houses the roll dates to 1897 "
            "(536, tapped August 1897; 540, January 1898; 549, August 1898).")],
}

def evidence(street, number):
    try:
        n = int(number)
    except (TypeError, ValueError):
        return None
    for lo, hi, text in STREET_EVIDENCE.get(street, []):
        if lo <= n <= hi:
            return text
    return None

def main():
    path = Path(sys.argv[1]); write = "--write" in sys.argv
    data = json.loads(path.read_text())
    R.renumbering_guard = lambda f, res, city=None: res   # the test is made below instead
    city = R.load_city(data)
    counts = {}
    for f in data["findings"]:
        if f.get("publish", {}).get("status") == "published":
            continue
        today = "2026-12-29"
        R_apn = None
        f.pop("conflict", None)
        written = f["address_as_written"].split()[0]
        if f.get("confidence") == "low":
            res = {"status": "unresolved", "checked_on": today,
                   "method": "Reading uncertain: a digit of the number or the year is not legible enough to place."}
        else:
            res = R.decide(city, f, today)
            if "-" not in written and not written.isdigit() and res.get("status") == "resolved":
                # 121A, 15½: a rear or second house on the lot; the join was made on the base number.
                res = {"status": "unresolved", "checked_on": today, "method": res["method"],
                       "note": f"A lettered or half number ({written}) is a rear or second house on the "
                               f"lot; the join was made on the base number only, which is another building."}
            R_apn = res.get("apn")
            if res.get("status") == "resolved":
                ev = evidence(f["street_name"], f.get("street_number"))
                yb = (city.roll.get(res.get("apn") or "") or {}).get("year_property_built") or ""
                try: yb = int(yb)
                except (TypeError, ValueError): yb = 0
                ty = int(f["date"][:4])
                if not ev:
                    res = {"status": "unresolved", "checked_on": today, "method": res["method"],
                           "note": "No check of this ledger's numbers on this block of the street yet."}
                elif not yb:
                    res = {"status": "unresolved", "checked_on": today, "method": res["method"],
                           "note": "The roll gives no year built to test the tap against."}
                elif abs(yb - ty) <= 3 or ty > yb:
                    res["method"] += f" {ev} The roll dates the building on this parcel to {yb}; tapped {ty}."
                elif yb == 1900:
                    res["method"] += f" {ev} The roll dates the building to 1900, its placeholder year; tapped {ty}."
                    f["conflict"] = (f"The Spring Valley Water Company recorded a water connection here in {ty}, "
                                     f"{1900 - ty} years before the assessor's 1900 date of construction.")
                else:
                    res = {"status": "rejected", "checked_on": today, "apn": res.get("apn"),
                           "path": res.get("path"),
                           "method": res["method"] + f" {ev}",
                           "note": (f"The roll dates the building on this parcel to {yb}, {yb - ty} years "
                                    f"after the {ty} tap: the connection served an earlier building, "
                                    f"and this page is about the later one.")}
        if res.get("status") == "resolved" and not (R.REPO / res["path"].strip("/") / "data.json").exists():
            # A tap alone does not earn a page (research/AGENTS.md, "Facts held for a page").
            res = {"status": "unresolved", "checked_on": today, "method": res["method"],
                   "note": "Placed, and held: the parcel has no page, and a water connection alone "
                           "does not earn one. Take it up once the parcel has a page."}
            f.setdefault("extra", {})["placed_apn"] = R_apn
        if res.get("status") == "resolved":
            # A later new-building contract or construction on the page itself says the
            # standing building came after the tap (510 Noe: tapped 1893, flats contracted 1901).
            page = json.loads((R.REPO / res["path"].strip("/") / "data.json").read_text())
            ty = int(f["date"][:4])
            later = [h for h in page.get("historical_record", [])
                     if h.get("kind") in ("building contract", "construction")
                     and str(h.get("date", ""))[:4].isdigit() and ty + 1 < int(str(h["date"])[:4]) < 1910]
            if later:
                h = later[0]
                res = {"status": "rejected", "checked_on": today, "apn": res.get("apn"), "path": res.get("path"),
                       "method": res["method"],
                       "note": (f"The page records a {h['kind']} dated {h['date']} ({h.get('source')}), after "
                                f"this {ty} tap: the connection served an earlier building.")}
                f.pop("conflict", None)
        f["resolution"] = res
        counts[res["status"]] = counts.get(res["status"], 0) + 1
        print(f'{f["id"]}  {res["status"]:<10} {f["address_as_written"]:<40} {(res.get("path") or "")[-40:]:<40} {(res.get("note") or "")[:70]}')
    print(counts)
    if write:
        path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    main()
