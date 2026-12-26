#!/usr/bin/env python3
"""Settle the trade-permit batch after `resolve_eas.py apply` and `corner.py --batch`.

    python3 research/tools/sf-municipal-record/place_trades.py research/findings/sf-municipal-record/trades-1910-1925.json

The rule is the source's own (dossier): a permit to an existing building says
nothing about when it was built, so a resolution stands only where the roll
dates today's building no later than the permit. A resolution onto a later
building, or a parcel with no roll year, goes back to `unresolved`. A
standing building with no page is held (`extra.placed_apn`). The corner and
offset judgements below were read off `corner.py --batch` by hand.
"""
import json, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
TODAY = "2026-12-26"

CORNERS = {
    "0042": {
        "status": "resolved", "apn": "3730032",
        "path": "/san-francisco/south-of-market/clementina-street/660/",
        "eas_address": "660 CLEMENTINA ST",
        "method": ("Corner, by hand: the record gives the northwest corner of Eighth and Clementina. "
                   "corner.py puts parcel 3730032 (267-269 8th St and 660 Clementina St, on both streets) "
                   "about 17 ft from the crossing on the record's side, with both side tests agreeing; the next "
                   "parcel on that corner is about 60 ft out. The roll dates the building 1911, before the 1920 permit."),
        "checked_on": TODAY, "by_hand": True,
    },
}
CORNER_NOTES = {
    "0012": "Offset, not placed: no parcel on the south side of Stevenson begins within 4 ft of 330 ft west of 7th Street.",
    "0014": "Corner, not placed: no parcel in the northwest corner of Hooper and 8th Street dates from 1913 or before.",
    "0020": "Corner, not placed: Army (now Cesar Chavez) and Harrison do not meet in EAS.",
    "0025": "Offset, not placed: no parcel on the east side of Fillmore begins within 4 ft of 62 ft 6 in south of Chestnut.",
    "0033": "Corner, not placed: the parcel nearest the northwest corner of 15th Street and Julian (80 Julian) has a retired roll row and fails the centreline test; the others are over 100 ft out.",
    "0044": "Offset, not placed: no parcel on the north side of Grove begins within 4 ft of 110 ft east of Gough.",
    "0045": "Corner, not placed: the corner parcel (The Cannery, 2801 Leavenworth) passes the side test and fails the centreline test, which refuses the placement.",
    "0050": "Corner, not placed: Quint and Burke do not meet in EAS.",
    "0052": "Offset, not placed: no parcel on the south side of Beach begins within 4 ft of 200 ft east of Powell.",
    "0058": "Corner, not placed: no parcel in the southeast corner of Barneveld and Jerrold dates from 1923 or before.",
    "0059": "Corner, not placed: no parcel in the northeast corner of Sherman and Cleveland dates from 1923 or before.",
    "0060": "Corner, not placed: the only 1923 parcel at Jerrold and Napoleon is on the wrong side; the parcel on the record's side is 108 ft out.",
    "0066": "Offset, not placed: no parcel on the east side of Mission begins within 4 ft of 80 ft north of 15th Street.",
    "0067": "Corner, not placed: no parcel in the southwest corner of Folsom and Erie dates from 1925 or before.",
}
# the published wording, where the generated sentence repeats itself or drops
# a detail the permit gives
DESC = {
    "0027": "The Board of Supervisors granted Sonnenschein Bros. a permit to run a cabinet shop here, using planers, stickers and jointers.",
    "0042": "The Board of Supervisors granted the California Cleaning and Dyeing Works a permit to run its cleaning and dyeing works here, storing up to 1,200 gallons of gasoline.",
    "0061": "The Board of Supervisors granted the Magnolia Metal Co. a permit for a furnace here, to cast babbitt metal.",
}
# numbered resolutions undone by hand
UNDO = {
    "0048": "The EAS point for 159 14th St lands on the parcel of 171-173 14th St, with 165 on a parcel in between: the point is short of the address, so the parcel is not this one.",
    "0062": "49 Rodgers is on a condominium unit the roll files at 23 Rodgers, and EAS puts 49 on no parcel of that map lot; the unit may be the building next door.",
}


def main():
    path = sys.argv[1]
    cache = os.path.join(REPO, ".cache/resolve-eas/roll.json")  # resolve_eas.py fetch fills it
    roll = {}
    for r in json.load(open(cache))["rows"]:  # latest roll year wins
        if r["parcel_number"] not in roll or r["closed_roll_year"] > roll[r["parcel_number"]]["closed_roll_year"]:
            roll[r["parcel_number"]] = r
    d = json.load(open(path))
    for f in d["findings"]:
        k = f["id"][-4:]
        res = f["resolution"]
        if k in DESC:
            f["description"] = DESC[k]
        if k in CORNERS:
            f["resolution"] = CORNERS[k]
            continue
        if k in CORNER_NOTES:
            f["resolution"] = {"status": "unresolved", "note": CORNER_NOTES[k], "checked_on": TODAY}
            continue
        if res.get("status") != "resolved":
            continue
        if k in UNDO:
            f["resolution"] = {"status": "unresolved", "note": UNDO[k], "checked_on": TODAY, "by_hand": True}
            continue
        apn = res["apn"]
        row = roll.get(apn) or {}
        year = row.get("year_property_built")
        permit = int(f["date"][:4])
        page = os.path.exists(os.path.join(REPO, res["path"].strip("/"), "data.json"))
        if not year or int(year) == 0:
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "by_hand": True,
                               "note": f"{res['eas_address']} is parcel {apn}, which the roll gives no build year, so nothing says the building of {permit} is the one standing."}
        elif int(year) > permit:
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "by_hand": True,
                               "note": f"{res['eas_address']} is parcel {apn}, whose building the roll dates {year}, after the {permit} permit: the permit was for an earlier building."}
        elif not page:
            f["extra"]["placed_apn"] = apn
            f["extra"]["placed_address"] = res["eas_address"]
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "by_hand": True,
                               "note": f"Placed on parcel {apn} ({res['eas_address']}, built {year}, before the permit); held until the parcel has a page: a trade permit alone does not seed one."}
        else:
            res["method"] += f" The roll dates the building {year}, no later than the {permit} permit."
    json.dump(d, open(path, "w"), indent=1, ensure_ascii=False)
    open(path, "a").write("\n")


if __name__ == "__main__":
    main()
