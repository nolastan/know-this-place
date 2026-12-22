"""Take up the held facts `check.py --held pages` listed on 2026-12-22.

One-off, kept for the record like the other take-up scripts: each finding is
published onto the page its parcel now has, declined, or kept back with the
"once the parcel had a page" wording. Run from the repo root; idempotent.
"""
import json
from pathlib import Path

TODAY = "2026-12-22"
F = Path("research/findings")
EDW08 = "https://archive.org/details/mccords-edwards-abstract-from-records_1908-07-01_no-5017-no-5169/page/n{}/mode/1up"


def edw(vol, kind, n, url):
    return {"id": f"edwards-abstract-{vol}-n{n}",
            "name": f"McCord's Edwards Abstract from Records, {VOLNAME[vol]} volume, {kind} (San Francisco Public Library scan, page image n{n})",
            "title": f"{kind.capitalize()}, page image n{n}", "query": url, "retrieved": TODAY}


VOLNAME = {"1908a": "January to June 1908", "1914": "1914", "1916": "1916", "1917": "1917"}


def pc(date, url):
    from datetime import date as d
    y, m, dd = map(int, date.split("-"))
    long = f"{dd} {d(y, m, dd).strftime('%B')} {y}"
    return {"id": f"sf-planning-commission-minutes-{date}",
            "name": f"San Francisco Planning Commission, minutes of the meeting of {long}",
            "label": "San Francisco Planning Commission minutes, SF Planning",
            "query": url, "retrieved": TODAY}


def ben(date, long, item_id, n):
    return {"id": f"building-engineering-news-{date}-n{n}", "name": f"Building and Engineering News, {long}",
            "label": "Building and Engineering News, San Francisco Public Library (Internet Archive)",
            "query": f"https://archive.org/details/{item_id}/page/n{n}/mode/1up", "retrieved": TODAY}


FILM = {"id": "sf-film-locations",
        "name": "San Francisco Film Commission, Film Locations in San Francisco (DataSF dataset yitu-d5am)",
        "label": "Film Locations in San Francisco, DataSF",
        "query": "https://data.sfgov.org/resource/yitu-d5am.json", "retrieved": TODAY}

# (findings file, id) -> plan. "pub" plans give kind, the page description
# (None: the finding's own), and the source record. Folded entries share one
# timeline item: "fold" names the id that carries it.
PLANS = {
    ("sf-film-locations/film-locations-2026", "film-locations-0829"): dict(kind="event", src=FILM),
    ("sf-film-locations/film-landmarks-2026", "film-landmarks-0044"): dict(kind="event", src=FILM),
    ("sf-lpab-minutes/minutes-2001-2008", "minutes-2001-2008-0091"): dict(kind="planning decision", src={
        "id": "sf-lpab-minutes-2004-03-17",
        "name": "San Francisco Landmarks Preservation Advisory Board, minutes of the meeting of 17 March 2004",
        "label": "San Francisco Landmarks Preservation Advisory Board minutes, SF Planning",
        "query": "https://default.sfplanning.org/meetingarchive/planning_dept/sf-planning.org/index.aspx-page=280.html",
        "retrieved": TODAY}),
    ("daily-pacific-builder/1912-jul-aug", "1912-jul-aug-0629"): dict(keep=(
        "Read once the parcel had a page (2026-12-22) and kept back: the page does not settle the storey "
        "conflict. The roll dates the standing building 1913 with four storeys; the record is a two-storey "
        "and basement brick store and warehouse, and the record gives no lot size to show the lot is this "
        "parcel rather than the next one east.")),
    ("pacific-wine-spirit-review/building-news-1906-1916", "building-news-1906-1916-0006"): dict(
        kind="occupancy",
        desc="A wine and spirit firm was to be settled in its new quarters here, at 242–246 Jackson Street, by 1 March 1913.",
        method_extra=" Taken up once the parcel had a page: EAS puts 220, 230 and 244 Jackson on parcel 0173007 and has no 242 or 246; the roll dates the building 1913, which fits new quarters ready that March.",
        src={"id": "pacific-wine-spirit-review-1913-01-20", "name": "Pacific Wine and Spirit Review, January 20, 1913",
             "label": "Pacific Wine and Spirit Review (Internet Archive)",
             "query": "https://archive.org/details/pwsr55301912311913sanfrich", "retrieved": TODAY}),
    ("sf-tall-building-inventory/tall-buildings-2018", "tall-buildings-0172"): dict(kind="structure", src={
        "id": "sf-tall-building-inventory",
        "name": "San Francisco Department of Building Inspection and ORCEM, Tall Building Inventory, as of October 1, 2018 (DataSF dataset 5kya-mfst)",
        "label": "Tall Building Inventory, DataSF",
        "query": "https://data.sfgov.org/resource/5kya-mfst.json?mapblocklot=0237014", "retrieved": TODAY}),
    ("edwards-abstract/edwards-1908a", "edwards-1908a-0034"): dict(
        kind="site history",
        desc=("An earlier building on this lot: trade contracts for a three-storey and basement class C building "
              "for the Babcock Estate Company, to Nathaniel Blaisdell's plans, were filed from 18 December 1907: "
              "Independent Elec Cons Co for the electrical work ($1,490); on 30 January 1908, Palace Hdwr Co for "
              "the trimming hardware ($1,125); and on 6 March 1908, Thomas Day Co for the gas and electrical "
              "fixtures ($1,885)."),
        method_extra=" The record's lot, W 121:9 by N 124 from the NW corner of California and Battery, is 15,097 sq ft, the roll's lot area for parcel 0238002 to the foot; the roll dates the standing building 1946 with eight storeys, so the 1908 building is an earlier one on the lot. The three contracts are one timeline entry.",
        src=[edw("1908a", "building contracts", 32, EDW08.format(32)), edw("1908a", "building contracts", 142, EDW08.format(142)),
             edw("1908a", "building contracts", 245, EDW08.format(245))]),
    ("edwards-abstract/edwards-1908a", "edwards-1908a-0210"): dict(fold="edwards-1908a-0034"),
    ("edwards-abstract/edwards-1908a", "edwards-1908a-0443"): dict(fold="edwards-1908a-0034"),
    ("sf-planning-commission-minutes/minutes-2023-2026", "minutes-2023-2026-0094"): dict(kind="planning decision", src=pc(
        "2024-09-26", "https://citypln-m-extnl.sfgov.org/Commissions/CPC/10_10_2024/Commission%20Packet/20240926_cpc_min.pdf")),
    ("sf-planning-commission-minutes/minutes-2015-2017", "minutes-2015-2017-0052"): dict(kind="planning decision", src=pc(
        "2015-06-11", "https://sfgov.org/sfplanningarchive/meeting/planning-commission-june-11-2015-minutes")),
    ("edwards-abstract/edwards-1917", "edwards-1917-0767"): dict(
        kind="building permit",
        method_extra=" Taken up once the parcel had a page: the page already carries J. Prout's contract of 4 April 1917 for a three-storey and basement frame apartment building here, the job this permit was issued for; the roll's one storey is the condominium parcels' figure, not the building's.",
        src=edw("1917", "building permits", 282, "https://archive.org/details/mccords-edwards-abstract-from-records_1918-01-02_no-7731-no-8030/page/n282/mode/1up")),
    ("sf-planning-commission-minutes/minutes-2015-2017", "minutes-2015-2017-0251"): dict(kind="planning decision", src=pc(
        "2016-12-08", "https://sfgov.org/sfplanningarchive/meeting/planning-commission-december-8-2016-minutes")),
    ("sf-supervisors-journal/board-minutes-2016-2026", "board-minutes-2016-2026-0328"): dict(kind="construction", src={
        "id": "sf-board-of-supervisors-minutes-2025-04-08", "name": "Board of Supervisors, minutes of the meeting of 2025-04-08",
        "label": "San Francisco Board of Supervisors minutes, sfbos.org",
        "query": "https://sfbos.org/sites/default/files/bag040825_minutes.pdf", "retrieved": TODAY}),
    ("building-engineering-news/v26-pt1-1926-jan-jun", "v26-pt1-1926-jan-jun-0554"): dict(
        kind="alteration",
        desc="A permit was sought to alter the front and remodel the interior of No. 498 Hayes for banking quarters, estimated at $1,500. G. Petterson was named as contractor. The owner was the French American Bank.",
        method_extra=" Read against the page image on 2026-12-22 (item 524): location, work, names and cost as printed; EAS puts 498 HAYES ST on this parcel.",
        src=ben("1926-02-06", "6 February 1926", "buildingengineer2616cont", 228)),
    ("building-engineering-news/v20-pt2-1920-jul-dec", "v20-pt2-1920-jul-dec-0903"): dict(
        kind="alteration",
        desc="A permit was sought for alterations for a market at No. 501 Hayes, with concrete work, estimated at $500. G. Ferroni was named as contractor. The owner was the San Francisco Realty Co.",
        method_extra=" Read against the page image on 2026-12-22 (item 2717): location, work, names and cost as printed; EAS puts 501 HAYES ST on this parcel.",
        src=ben("1920-11-27", "27 November 1920", "buildingengineer2010cont", 522)),
    ("sf-planning-commission-minutes/minutes-2023-2026", "minutes-2023-2026-0221"): dict(kind="planning decision", src=pc(
        "2026-02-26", "https://citypln-m-extnl.sfgov.org/Commissions/CPC/3_12_2026/Commission%20Packet/20260226_cpc_min.pdf")),
    ("daily-pacific-builder/1908-jan-apr", "1908-jan-apr-1592"): dict(
        kind="building contract",
        desc="A building contract was reported for a three-storey frame dwelling at the northwest corner of California Street and Sixth Avenue (all work except certain trades), at $9,820. The Lattig Construction Co. was named as contractor.",
        method_extra=" Taken up once the parcel had a page: the roll dates the standing building 1908 with three storeys, as the record describes.",
        src={"id": "daily-pacific-builder-1908-04-03-n321", "name": "Daily Pacific Builder, 3 April 1908",
             "label": "Daily Pacific Builder, San Francisco Public Library (Internet Archive)",
             "query": "https://archive.org/details/dailypacificbuil1908fwdo/page/n321/mode/1up", "retrieved": TODAY}),
    ("sf-planning-commission-minutes/minutes-2006-2014", "minutes-2006-2014-1087"): dict(kind="planning decision", src=pc(
        "2014-09-04", "https://default.sfplanning.org/meetingarchive/planning_dept/sf-planning.org/index.aspx-page=3923.html")),
    ("edwards-abstract/edwards-1914", "edwards-1914-0799"): dict(
        kind="alteration",
        method_extra=" Taken up once the parcel had a page: the lot is the corner lot at SW 3rd Avenue and Clement, and the roll dates the standing building 1908, before the work.",
        src=edw("1914", "building contracts", 561, "https://archive.org/details/mccords-edwards-abstract-from-records_1915-01-02_no-6829-no-7128/page/n561/mode/1up")),
    ("legacy-business-registry/registry-2015-2026", "legacy-business-0752"): dict(kind="occupancy", src={
        "id": "legacy-business-registry-lbr-2018-19-032",
        "name": "San Francisco Office of Small Business, Legacy Business Registry application and staff report, Picture Machine Tattoo (LBR-2018-19-032)",
        "label": "Legacy Business Registry application, San Francisco Office of Small Business",
        "query": "https://www.sf.gov/sites/default/files/2024-10/item_3c._lbr-2018-19-032_picture_machine.pdf", "retrieved": TODAY}),
    ("building-engineering-news/v24-pt2-1924-jul-dec", "v24-pt2-1924-jul-dec-0083"): dict(
        kind="construction",
        desc="A permit was sought for a two-storey frame dwelling with a basement, estimated at $6,000.",
        method_extra=" Read against the page image on 2026-12-22 (item 2966): the cost, $6,000, is legible on the image where the OCR lost it; no architect; the owner is a private person and is not named.",
        extra={"cost_usd": 6000},
        src=ben("1924-07-12", "12 July 1924", "buildingengineer24219cont", 76)),
    ("sf-planning-commission-minutes/minutes-2018-2023", "minutes-2018-2023-0701"): dict(kind="planning decision", src=pc(
        "2022-06-23", "https://commissions.sfplanning.org/cpcpackets/20220623_cal_min.pdf")),
    ("edwards-abstract/edwards-1916", "edwards-1916-0552"): dict(
        kind="building contract",
        method_extra=" Taken up once the parcel had a page: the roll dates the standing building 1916 (it gives two storeys; the record one).",
        src=edw("1916", "building contracts", 522, "https://archive.org/details/mccords-edwards-abstract-from-records_1917-01-02_no-5625-no-7429-no-7728/page/n522/mode/1up")),
    ("sf-planning-commission-minutes/minutes-2018-2023", "minutes-2018-2023-0698"): dict(kind="planning decision", src=pc(
        "2022-06-16", "https://commissions.sfplanning.org/cpcpackets/20220616_cal_min.pdf")),
    ("sf-planning-commission-minutes/minutes-2023-2026", "minutes-2023-2026-0154"): dict(kind="planning decision", src=pc(
        "2025-05-08", "https://citypln-m-extnl.sfgov.org/Commissions/CPC/5_22_2025/Commission%20Packet/20250508_cpc_min.pdf")),
    ("sf-permit-architects/new-buildings-2001-2026", "permit-architects-0274"): dict(
        kind="construction",
        desc="The 8-story apartment building with 105 homes was designed by Leddy Maytum Stacy Architects, with Swinerton Builders as general contractor; its building permit, issued in October 2023, was completed in August 2026.",
        method_extra=" Taken up once the parcel had a page. The page says the building opened in 2025, so the description dates the permit's completion, not the building's.",
        src={"id": "sf-permit-architects-202212229038",
             "name": "Department of Building Inspection, building permit 202212229038 (DataSF dataset cw8k-gwb7, Building Permits with Contractor, Subcontractor, Architect, Designer, or Engineer)",
             "label": "Building permit 202212229038, DBI",
             "query": "https://dbiweb02.sfgov.org/dbipts/default.aspx?page=Permit&PermitNumber=202212229038", "retrieved": TODAY}),
    ("sf-planning-commission-minutes/minutes-2023-2026", "minutes-2023-2026-0005"): dict(kind="planning decision", src=pc(
        "2023-11-02", "https://citypln-m-extnl.sfgov.org/Commissions/CPC/11_30_2023/Commission%20Packet/20231102_cpc_min.pdf")),
    ("sf-supervisors-journal/board-final-maps-1998-2018", "board-final-maps-1998-2018-0247"): dict(
        kind="planning decision",
        method_extra=" Taken up once the parcel had a page: the building's condominium parcels, lots 046-057, answer to 1117 and 1125 Ocean Avenue, and its page is at 1125.",
        src={"id": "sf-bos-file-061558",
             "name": "San Francisco Board of Supervisors, File No. 061558 (Motion No. M06-122), passed 2006-11-21",
             "label": "San Francisco Board of Supervisors, Legislative Research Center",
             "query": "https://sfgov.legistar.com/LegislationDetail.aspx?ID=13782&GUID=70F87B25-84D6-4F0E-8FFF-271847ADD7FE",
             "retrieved": TODAY}),
}


def main():
    import sys
    sys.path.insert(0, "research/tools")
    import check
    import pagejson
    pages = check.pages_by_apn()
    files = {}
    pages_touched = {}
    for (fb, fid), plan in PLANS.items():
        path = F / f"{fb}.json"
        if path not in files:
            files[path] = pagejson.load(path)
        data = files[path][0]
        f = next(x for x in data["findings"] if x["id"] == fid)
        res = f["resolution"]
        if res.get("status") != "unresolved":
            continue  # already taken up
        apn = (f.get("extra") or {}).get("placed_apn") or res.get("apn")
        if "keep" in plan:
            res["note"] = plan["keep"]
            res["checked_on"] = TODAY
            continue
        page = pages[apn.upper()]
        page = page if isinstance(page, str) else page[0]
        prior = res.get("method") or ""
        res.clear()
        res.update({"status": "resolved", "apn": apn, "path": page,
                    "method": (f"Placed on parcel {apn} when the batch was read ({prior.rstrip('.')})."
                               if prior else f"Placed on parcel {apn} when the batch was read.")
                              + plan.get("method_extra", " Taken up once the parcel had a page from another source."),
                    "checked_on": TODAY, "by_hand": True})
        f["extra"].pop("placed_apn", None)
        f["extra"].update(plan.get("extra", {}))
        f["publish"] = {"status": "published", "pr": "TBD"}
        if "fold" in plan:
            f["note"] = f"Folded into the timeline entry of {plan['fold']}, which cites this contract's page image too."
            continue
        if plan.get("desc"):
            f["note"] = f"Description rewritten when the held fact was taken up on {TODAY}; it is the text published on the page."
            f["description"] = plan["desc"]
        dj_path = Path(page.strip("/")) / "data.json"
        if dj_path not in pages_touched:
            pages_touched[dj_path] = pagejson.load(dj_path)
        dj = pages_touched[dj_path][0]
        srcs = plan["src"] if isinstance(plan["src"], list) else [plan["src"]]
        have = {s["id"] for s in dj["sources"]}
        for s in srcs:
            if s["id"] not in have:
                dj["sources"].append(s)
        hr = dj.setdefault("historical_record", [])
        entry = {"date": f["date"], "kind": plan["kind"], "description": f["description"],
                 "source": srcs[0]["id"] if len(srcs) == 1 else [s["id"] for s in srcs]}
        if not any(h.get("description") == entry["description"] for h in hr):
            hr.append(entry)
    for path, (data, fmt) in list(files.items()) + list(pages_touched.items()):
        pagejson.save(path, data, fmt)
    print(f"{len(files)} findings files, {len(pages_touched)} pages")


if __name__ == "__main__":
    main()
