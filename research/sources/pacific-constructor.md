# pacific-constructor — *Pacific Constructor*, San Francisco construction weekly 1932-39 (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `pacific-constructor-<YYYY-MM of the first report>`, e.g. `pacific-constructor-1935-07`.
>
> - **Kind:** construction trade weekly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — 7 to 15 MB of OCR per volume, item by item; nothing indexes an address in it.
> - **Coverage:** vols. 15-21 (late 1931 to early 1939), all 7 SFPL items extracted; numbered addresses placed; named buildings among the corner and offset reports placed by hand; corner-located houses, flats and stores placed only where an offset is given (49 held).
> - **Local corpus:** `research/corpora/pacific-constructor/` (IA `_djvu.txt`, one file per volume)

> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** *Pacific Constructor* (Stark-Rath Printing and Publishing Co.,
  547 Mission Street), the weekly "with which is consolidated Building and
  Engineering News" — the continuation of `building-engineering-news`, whose
  last volume ends in January 1932. It covers the whole West Coast; the San
  Francisco part is a stream of project headlines in the B&EN manner:
  "Contract Awarded. ALTERATIONS Cost, $2000 SAN FRANCISCO. No. 879 O'Farrell
  Street. … Owner — … Architect — … Contractor — …". A project is reported
  several times as it moves from plans to bids to contracts and sub-contracts.
  Public works bids (city, Army, Harbor Commission) are interleaved and are
  mostly not building facts.
- **Where:** Internet Archive, SFPL collection: `pacificconstruct1532asso`
  (vol. 15, 1931-32, partial), `pacificconstruct1633asso` (1933),
  `pacificconstruct1734asso` (1934), `pacificconstruct1835asso` (1935),
  `pacificconstruct1936asso` (1936), `pacificconstruct2037asso` (1937),
  `pacificconstruct2139asso` (1938). Download
  `https://archive.org/download/<id>/<id>_djvu.txt`; cite
  `https://archive.org/details/<id>`.
- **How to get at it:** `/mnt/project-files/pacific-constructor/extract.py`
  takes every "Cost, $… SAN FRANCISCO." headline with its fields, dated by
  the page-header date line (a date alone on a line, kept only when it sits
  within 40 days of its neighbours); `build.py` groups the
  reports that give a street number into one draft finding per address for
  `resolve_eas.py fetch/apply`; descriptions are then written by hand
  (`descs.py`) and `curate.py` publishes them.
- **What is actually usable:** architect, contractor and engineer for
  alterations, additions and new buildings, with the work described ("Alterations
  and additions to cafe", "Ten-story reinforced concrete office building …
  terra cotta facing"), and the firm or institution that owned the building.
- **Cautions:**
  - Owners who are people are left out and cut from `raw.text`; "Owner and
    Builder" individuals likewise. Firms, institutions and the city are named.
  - OCR costs gain and lose digits: give a cost only where two reports agree.
  - About 85% of reports give a corner or an offset ("E Twentieth Ave. 115 N
    Ocean Avenue"), not a number; they need `corner.py`.
  - Many projects also appear in *The Architect and Engineer* (read in full
    as `architect-engineer-california`): check the page for the same project
    before publishing.
  - Drop alterations to buildings the roll dates after the report: the
    building altered is gone.
  - A date alone on a line is not always the page header: bid and opening
    dates are set the same way ("June 30, 1934." inside a 1933 volume), and a
    few pages are misbound. The first pass dated by the nearest such line and
    misdated about 350 reports (5 published findings were re-dated with
    `fixdates.py`); `extract.py` now keeps a date only near the median of the
    four on either side. Check a report against its repeats when the
    month matters.
  - The named-building reports (a corner plus "Hotel St. Francis", "Marina
    Junior High School") are the best of the corner reports: `descs2.py` /
    `curate2.py` place them by hand on the page for that building.
- **Citation label:** "Pacific Constructor, July 1935" with the item URL; the
  locator gives the first report's date and how many reports there were.

- **Verified:** 2026-11-29 (7 volumes: 4,663 SF reports → 772 with a number
  → 590 addresses → 384 placed, 262 on pages → 51 published on 51 pages,
  after dropping 10 already on pages from The Architect and Engineer. They
  include W. D. Peugh's ten-storey 417 Montgomery (1935), the Weinstein Co.
  store at 1041 Market by Hyman & Appleton (1933), Miller & Pflueger at the
  Bal Tabarin and the Frank Nolan Drayage Co., Julia Morgan's two jobs at
  300 Page and 2423 Polk, Wurster, Gutterson and Kelham residence work, and
  the SPCA's animal hospital by D. D. Stone.) Second pass the same day: the
  1,143 corner/offset reports naming an architect and not a house, deduplicated
  to 760 and read; 60 placed by building name on 53 pages
  (`projects-1932-1939-named.json`): Richard Neutra at the Schlage Lock factory
  and the Stecher-Traung lithograph plant, Julia Morgan's raising of the Hearst
  Building, Roller's Central Tower contract, the Hotel Empire conversion of
  the William Taylor Hotel, the Federal Building's $2,513,000 contract, the
  Grace Cathedral nave bays, the Japanese Y.M.C.A. and Buddhist church, and
  school contracts (Sunshine, Francis Scott Key, St. Emydius, St. Philip's).
  A third look the same day took the 58 corner reports of $10,000 or more for
  non-house work that the second pass had not placed, and ran `corner.py` on
  each: 6 more placed (the Haight Theatre remodel, then on the Straight
  Theater's lot; the Venetian Bakery; the Portalhurst church; the Flood
  Building; the St. Francis's Mural Room; the Richmond Masonic hall), making
  66 on 59 pages. The rest are Marina and Richmond apartments on lots with no
  page, or corners where no lot matched the roll year and storeys.
  Then the offset reports for new construction ("N Fourteenth St 169 W
  Guerrero St"): 193 distinct locations measured with `corner.py --batch
  --json` (`curate3.py`, `projects-1932-1939-offsets.json`); 56 had exactly
  one lot passing the frontage, side, centreline and roll-year tests. 7 of
  those are on pages and were published (H. C. Baumann's 14th Street
  apartments and Chestnut Street market, John J. Foley's Sacred Heart convent,
  and four contractor credits); the other 49 are held for a page. The
  17 alterations given by an offset, run the same way with `built_by`, added
  George W. Travis's eight-storey annex to the Natalia Apartments (423
  Stockton) and a fire repair at 2417 Harrison, with one more held: 9
  published, 50 held. `corner.py --retest` passes all 9. Last, the
  corner-quadrant reports for new buildings ("NE cor. Sacramento St. and
  Presidio Ave."): 108 corners through `corner.py --batch` with `quad`, year
  and storeys; 9 had a lot passing, of which only Earle Bertz's store at 3296
  Sacramento (lot 3,492 sq ft against the report's 35 by 100) was new and on
  a page. It went into the named batch. The same quadrant test with
  `built_by` over the corner alterations naming an architect put 8 more on
  pages (W. D. Peugh's added storey on the Schenley warehouse at 900 Battery,
  Hyman & Appleton's Lachman Bros. marquee at 2001 Mission, Meussdorffer's
  remodel of the Bristol Hotel at 48 Mason, among them): the named batch is
  now 75 on 67 pages. Its `raw.text` keeps only the report's own fields: an
  owner only when it is a firm, and each field cut where the next report's
  text runs in.

**Quadrant corners, all of them (2026-12-03).** Every report whose location
is a quadrant corner and that no earlier batch had placed (334, of 347
parsed; ordinal names spelt out, 39 OCR-broken street names repaired by
nearest match and run again) through `corner.py --batch --json`, with `year`
for new work and `built_by` for alterations: a report is kept where exactly
one parcel lies on the stated quadrant by centroid and both centrelines,
within 80 ft of the crossing and 25 ft nearer than the next. Twelve passed:
8 on pages (alterations at 201 Pine by C. O. Clausen, at 603 Jackson by
Fabre and Hildebrand, Goodyear's at 1517 Mission, Chanslor & Lyons's at 726
Polk, among them) and 4 held (`projects-1932-1939-corners`). Two more fell
on pages where the same contract was already published from *Organized
Labor* (1551 Larkin, 735 Montgomery) and were left out. Costs are given only
where two reports agree. The rest of the corner reports are corners with no
quadrant, which do not place. Scripts `mkbatch.py`, `corners.py` in
`/mnt/project-files/pacific-constructor/`.
