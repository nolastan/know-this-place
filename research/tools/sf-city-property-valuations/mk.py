"""Turn the readers' rows of the 1941 city property valuation into findings.

Input: placed.json (rows joined to pages by block + lot area, see place.py in
the dossier). Output: research/findings/sf-city-property-valuations/valuation-1941.json
Each dated row gives one finding per year in its DATE BUILT column, plus one
for a "(Reconstr. 1934-35)" note. Rows with no page are written unresolved.
"""
import json, re, sys
SRC, OUT = sys.argv[1], sys.argv[2]
rows = json.load(open(SRC))
NAMES = {
 12: "Engine Company No. 28 and Chemical Company No. 1", 29: "Engine Company No. 1",
 39: "Engine Company No. 41", 86: "Engine Company No. 8 and Truck Company No. 4",
 153: "Engine Company No. 21", 157: "Truck Company No. 12 and Chemical Company No. 5",
 195: "Engine Company No. 36 and Truck Company No. 14", 221: "Engine Company No. 22",
 228: "Engine Company No. 45", 259: "Engine Company No. 49", 317: "Engine Company No. 24",
 334: "Engine Company No. 39 and Truck Company No. 15",
 378: "Engine Company No. 4, two water towers, an air compressor and a searchlight engine",
 392: "Engine Company No. 35 and Truck Company No. 8", 425: "Engine Company No. 37 and Truck Company No. 9",
 454: "Engine Company No. 11", 493: "Engine Company No. 43", 612: "Engine Company No. 18",
 640: "Truck Company No. 11 and Chemical Company No. 7",
 19: "350 Union Street school", 32: "Commodore Stockton School annex", 209: "Frank McCoppin School",
 375: "Horace Mann Junior High School", 423: "Sunshine School (Buena Vista)", 629: "Longfellow School",
 638: "James Lick Junior High School", 644: "Glen Park School", 152: "Lowell High School",
 194: "George Washington High School", 79: "old North End Police Station",
 119: "Health Center and Central Emergency Hospital", 349: "Board of Education's Harrison Street warehouse",
 393: "Fire Department's Pumping Station No. 1", 401: "Municipal Railway's car barn",
 300: "Fire Department's Ashbury Tank", 53: "Water Department office", 58: "Main Library",
 118: "High School of Commerce athletic field", 406: "Buena Vista School", 127: "Hearst School",
 49: "Chief Sullivan Memorial Home",
}
def name(o):
    if o['i'] in NAMES: return NAMES[o['i']]
    n = re.split(r'\s*/\s*\(', o['description'])[0].replace(' / ', ' ').strip()
    if o['department'] == 'Library': n += ' Library'
    return n
def blockkey(b):
    m = re.match(r'^(\d+)-?([A-Z]?)', b.strip().upper()); return m.group(1).zfill(4) + m.group(2)
F, n = [], 0
def add(o, date, kind, desc, extra_note=None):
    global n; n += 1
    pick = o.get('pick')
    f = {"id": f"valuation-1941-{n:04d}", "date": date, "date_precision": "year", "kind": kind,
         "address_as_written": "Block " + ", ".join(o['blocks']) if o['blocks'] else "(no block printed)",
         "description": desc,
         "extra": {"assessor_block_as_recorded": blockkey(o['blocks'][0]) if o['blocks'] else None,
                   "department": o['department'], "dates_built_as_printed": o['dates_built'],
                   "construction_class": o['constr'], "land_area_sqft_as_printed": o['land_area'],
                   "building": re.split(r'\s*/\s*\(', o['description'])[0].replace(' / ', ' ')},
         "citation": {"label": "Real Estate Department, City and County of San Francisco, Valuation of Real Property Owned by the City and County of San Francisco, June 30, 1941",
                      "url": f"https://archive.org/details/valuationofrealp1940sanf/page/n{o['leaf']}/mode/1up",
                      "corpus_path": "research/corpora/sf-city-property-valuations/1941",
                      "locator": f"{o['page']}, leaf n{o['leaf']} (the block-order list of the 1941 valuation, bound after the 1940 edition)"},
         "raw": {"text": " | ".join(x for x in [", ".join(o['blocks']), o['description'], o['department'], " ".join(o['dates_built']), " ".join(o['constr']), o['land_area'] or ""] if x)},
         "confidence": "high" if not o.get('doubt') else "medium"}
    if o.get('doubt'): f['raw']['note'] = "Reader's note on the page image: " + o['doubt']
    if not f['extra']['assessor_block_as_recorded']: del f['extra']['assessor_block_as_recorded']
    if pick:
        _, apn, path, la, pc, am = pick
        f['resolution'] = {"status": "resolved", "apn": apn, "path": path, "checked_on": "2026-12-24", "by_hand": True,
            "method": f"Assessor block {', '.join(o['blocks'])} as printed; the page's parcel is on that block and its lot area ({la:g} sq ft) matches the printed land area ({o['land_area']} sq ft) within " + ("0.6%" if o.get('by_tight_area') else "3%") + (", and the page's own record names the same building or its use" if not o.get('by_tight_area') else ", the only parcel with a page on the block within 3% of it") + "."}
    else:
        why = "no page on the printed block" if not o['npages'] else "no page on the printed block has a lot area within 3% of the printed land area together with the building's name or use"
        f['resolution'] = {"status": "unresolved", "note": why + "; not placed."}
    if extra_note: f['note'] = extra_note
    F.append(f); return f
for o in rows:
    nm = name(o)
    fire = o['department'] == 'Fire' and o['i'] in NAMES and 'Company' in nm
    yb = o.get('yb'); gone = isinstance(yb, int) and yb > 1941
    for k, d in enumerate(o['dates_built']):
        if not re.fullmatch(r'\d{4}', d): continue
        if gone:
            desc = (f"A firehouse built in {d} for {nm} stood here in 1941." if fire else
                    f"The {nm} building that stood here in 1941 was put up in {d}." if k == 0 else
                    f"Another building or wing of the {nm} that stood here in 1941 was put up in {d}.")
            kind = "site history"
        else:
            desc = (f"The firehouse here, for {nm}, was built in {d}." if fire else
                    f"The {nm} building here was put up in {d}." if k == 0 else
                    f"Another building or wing of the {nm} here was put up in {d}.")
            kind = "construction"
        add(o, d, kind, desc)
    if 'Reconstr. 1934-35' in o['description']:
        add(o, "1934", "alteration", f"The {nm} building here was reconstructed in 1934–35.")
json.dump({"source_id": "sf-city-property-valuations", "batch": "valuation-1941", "read_on": "2026-12-24",
           "notes": "", "coverage": {}, "findings": F}, open(OUT, 'w'), indent=1, ensure_ascii=False)
print(len(F), sum(1 for f in F if f['resolution']['status'] == 'resolved'))
