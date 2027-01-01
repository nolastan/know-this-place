# sf-municipal-reports — San Francisco Municipal Reports (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-municipal-reports-<fiscal year>`, e.g. `sf-municipal-reports-1909-10`.
>
> - **Kind:** annual reports (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — thousand-page volumes whose OCR text is reachable only item by item; no index names a building.
> - **Coverage:** the City Architect's reports for fiscal years 1907-08 through 1912-13 (vols 57-62) read; the Park Commissioners' reports in every volume from FY1869-70 to FY1906-07 read (47 volumes on disk, FY1859-60 onward). *Real Estate Owned by the City* (1909) read whole (schools, fire lots, and parks, squares and other property). The pre-1906 schools, fire and public-works reports are unread.
> - **Local corpus:** `research/corpora/sf-municipal-reports/` (IA `_djvu.txt`, one file per volume)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The city's annual bound reports, one volume per fiscal year
  (July to June), printed by the Board of Supervisors from 1859 to 1917. Each
  holds every department's report. For buildings the useful parts are the
  **Report of the City Architect** (from 1907-08: each school, firehouse, police
  station, hospital and the new City Hall built from the 1904 and 1908 bonds,
  with contractor, architect, contract price and dates of letting and
  completion), the **Superintendent of Schools' property list** ("Names and
  location of schools", one line per school with its street corner) and the
  **Fire Department roster** (each company with its house number).
- **Where:** Internet Archive, collection of the San Francisco Public Library
  scans. Items `sanfranciscomuni56sanfrich` to `…61sanfrich` (FY1906-07 to
  1911-12) and `munisanfrancisco62sanfrich` to `…66sanfrich` (FY1912-13 to
  1916-17). Download `https://archive.org/download/<id>/<id>_djvu.txt`.
- **Getting at it:** grep the volume for "CITY ARCHITECT" to find the report
  (vol 57 pp. 736-742, vol 58 pp. 565-571, vol 59 pp. 606-632, vol 60
  pp. 919-927, vol 61 pp. 1077-1087, vol 62 pp. 579-582). Page numbers are the
  printed running numbers in the OCR. Vol 56 has no City Architect report.
- **Usable:** one finding per building contract or completion, with the
  contractor (builder) and the architect where the report names one. The
  City Architect designed most buildings himself; outside architects are named
  for the big schools and the firehouses of 1909-12.
- **Cautions:**
  - The reports name a school or engine company, not an address. Place a school
    by the same volume's school property list and a firehouse by the Fire
    Department roster (both give the corner or house number), then by the
    `near` search of the scratch locator. Three schools (Garfield, Laguna
    Honda, Sunnyside) were left unplaced because the reports and lists give
    different corners.
  - Outside Lands lettered avenues: B = Balboa, C = Cabrillo, H = Irving,
    I = Judah, J = Kirkham.
  - The roll's `year_property_built` of 1900 on school parcels is a
    placeholder; check the building against the page before setting spec rows.
    Spec rows (`building.builder`, `building.architect`) were set only where the
    standing building is the one the report describes; replaced buildings get a
    `site history` entry.
  - The 1913-14 bond tables (vol 63 pp. 322-340, Board of Public Works
    bookkeeper's report) come out column-scrambled in the OCR: the school, the
    contractor and the amounts land in separate runs, and rows slide between
    schools (the OCR puts Albert Pissis under Girls' High; the image puts him
    under Oriental). Read them from the page images,
    `https://archive.org/download/munisanfrancisco63sanfrich/page/n<page+17>_w1400.jpg`;
    the names are on the even page and the amounts on the odd page facing it.
    Vols 64-66 print no comparable tables that the OCR finds.
  - Landmark pages (firehouses, City Hall) already carry National Register or
    Article 10 text: trim to what is new and note price conflicts (contract
    price against finished cost).
  - Skipped as not building facts: the 1908 survey of the City Hall ruin,
    temporary schools and sheds, repairs, yard work and playground field houses.
- **People:** contractors, architects and the City Architect only. The reports
  name no private owners.
- **Citation label:** "San Francisco Municipal Reports for the fiscal year
  <fy>, Report of City Architect, p. N", URL the IA item page.
- **Scripts:** `/mnt/project-files/sf-municipal-reports/` (`F.py` the findings
  spec, `convert.py` builds the findings file and must not be re-run over a
  resolved file, `publish.py` with `MR_PR`).
- **The Park Commissioners' reports (FY1870-71 to 1906-07).** Bound into
  every volume from the 1870 parks act onward; find them with
  `grep -n "P.RK  COMMISSION"` (OCR doubles spaces). Narrative years
  (1870-93, 1894-95, 1896-97, 1898-99, and the supplemental report for
  calendar 1900 in vol 50 pp. 60-62) say what was built, given, named and
  opened, with architects, contractors and donors. 1893-94, 1895-96, 1897-98
  and 1899-1907 print only accounts: a ledger line per feature per year,
  which dates a feature's building to the fiscal year and nothing finer.
  Facts go on the Golden Gate Park place pages and the squares' place pages
  (the Commission took the city's squares over on January 6, 1900); a fact
  about the park as a whole goes on its parcel page, 6101 Fulton (1700001).
  Old names: Stow Lake = Blue Heron Lake; Park Lodge = McLaren Lodge;
  Children's Quarters / "Dairy" / Sharon Quarters = the Sharon Building;
  Concert Valley / Music Court = Music Concourse; athletic field / Stadium =
  Polo Field; Mission Park = Mission Dolores Park; Alvord Lakelet = Alvord
  Lake. Volume-specific bound-ins worth knowing: the 1870 act (vol for
  1869-70, Supplement LXXI p. 605), the Dewey and McKinley monument
  committees' reports (1902-03 pp. 1105-1113), the Board of Health's report
  on the Park Emergency Hospital (1901-02 pp. 430-431).
- **Park-report cautions:**
  - The IA item numbers are volume numbers, not years:
    `sanfranciscomuni37sanfrich` is FY1886-87 and `…56` is FY1905-07. The
    item titles (`archive.org/metadata/<id>/metadata/title`) give the year.
  - The 1889-90, 1894-95 and 1896-97 reports carry a retrospective "objects
    of interest" survey restating earlier facts, sometimes with the wrong year
    (the Conservatory fire as 1882; the FY1882-83 report itself is the
    contemporaneous record). Date a fact from the year it happened, not from
    a survey's restatement.
  - In the account-only years the OCR sets item names and amounts in separate
    runs (vols 51, 52, 53, 55): match an amount to its item by the column
    total, and publish no amount where the order is in doubt (the 1901-02
    tunnel and windmill tower: $4,407.18 and $4,127.83, order unknown).
  - Printed page to IA leaf: `<id>_page_numbers.json` maps them
    (`archive.org/download/<id>/page/n<leaf>_w1400.jpg`); vol 42 p. 117 is
    leaf n156. Read a name against the image when it matters: p. 117 prints
    "H. Page Brown" for the architect A. Page Brown; the page says "Page
    Brown".
  - Most of what the reports describe is gone: the Casino, the aviary, the
    first music stand, the Sweeny Observatory, the first Beach Chalet and
    boathouse, the old Park Lodge. A predecessor fact goes on the place page
    that replaced it as `site history`; the rest stays unresolved.
- **Remaining:** the rest of the pre-1906 volumes (Board of Public Works and
  Superintendent of Schools reports on the 1870s-1900s schools and
  firehouses, which locate buildings by block face in pre-1909 numbering),
  and the 1913-17 tables from the page images. One fact is held
  for a page (`check.py --held`): Engine No. 1 at 451 Pacific (block 175 lot 27).
- **Verified:** 2026-11-25 (Park Commissioners' reports FY1869-70 to 1906-07: 47 volumes on disk, 37 with park material, read in full by five parallel readers and every quote re-checked against the OCR. 393 facts; 232 placed on a place page or the park parcel, 91 published as 88 timeline entries on 39 pages, 141 declined as minor or already on the page, 161 unresolved for want of a page. Learned: a park report names features, not parcels, and the park's place pages are the address book for it; the account-only years still date a feature to its fiscal year.) 2026-11-25 (FY1913-14 bond tables read from the images: 6
  school contracts, 5 on pages and 1 held (Marshall, 1575 15th); builder set
  on Columbus, 1541 12th, and Washington Irving, 350 Broadway; Glen Park and
  Cooper not placed.) 2026-11-25 (6 City Architect reports read, 72 findings, 38
  placed and published on 35 pages, 14 of them seeded school pages, 33
  unplaced with a reason, 1 held. Learned: a public-works report names
  buildings, not addresses; the same volume's school list and fire roster are
  the address book for it.)

- **2026-11-28, not pursued:** the pre-1906 volumes sampled (FY1890–91, vol.
  41; FY1900–01, vol. 51) hold accounts, gas-lamp tables, fire rules and
  complaint lists, with almost nothing at an address; vols 64–66 (FY1914–17)
  have no City Architect report and no bond-contract tables in the OCR.
- **Verified:** 2026-11-30 (`city-real-estate-1909`: *Real Estate Owned by
  the City and County of San Francisco and Historical Data Relating to Same*,
  published by the Board of Supervisors on 1 July 1909 to restore the
  1898-99 report's property inventory lost in 1906, SFPL copy
  `realestateownedb00sanf`, cited as `sf-municipal-reports-real-estate-1909`.
  Every city lot by metes and bounds, with deeds, court cases and, for fire
  and school lots, each building's build year, cost and fate. Read: the 77
  school lots (pp. 144-196). 14 facts on 13 school pages, each lot checked
  against its assessor block's street faces in EAS; most schools still on
  their 1909 lot already carry the same buildings from the school
  department's annual reports, and schools that have since moved (Lowell,
  Denman, Madison, Fremont, Winfield Scott, Spring Valley, Edison, Horace
  Mann) were not placed, their old lots now subdivided. The Glen Park entry
  repeats University Mound's 1908 building word for word and was left out.
  Sellers' and donors' names are not carried. Verified 2026-12-01: the fire
  department lots (pp. 125-143), 41 entries, mostly a building type and cost
  with no date; 6 facts on 6 firehouse pages (Engine 31 Green St, 35 Bluxome,
  7 16th St, 33 Broad, 30 Waller, 22 Tenth Ave), each matched by block face,
  corner distance and engine company. Lots whose firehouse has moved (Bush
  St, Engine 2) or whose page lacks one were not placed. The parks, squares and other property were read on
  2027-01-01 (below). Parser and scripts:
  `/mnt/project-files/sfpl-sweep/re_parse.py`, `re_schools.py`,
  `city_property.py`, `city_property_fire.py`.)
- **Verified:** 2027-01-01 (`city-real-estate-1909-parks`: *Real Estate
  Owned by the City*, the section "Parks, Squares and Other Property",
  pp. 44-125, about 150 headed entries, read whole by three parallel readers
  (OCR lines 2871-9100) and every quote checked against the OCR. 409 facts;
  40 published on 24 pages (17 place pages, 7 address pages), 79 folded into
  the published entries, 290 unresolved, almost all because the property has
  no page: tide-land market places, city-slip and Mission Creek lots, roads,
  charity lots of the 1870s, the old City Hall, the Sailors' Home. What landed:
  acquisition and dedication dates with prices for Mission Dolores Park (the
  two blocks bought from Congregations Emanu-El and Sherith Israel in 1905),
  Pioneer Park (the 1876 gift), Duboce Park, Holly Park, Garfield Square, South
  Park, St. Mary's Square, Columbia Square (now Victoria Manalo Draves Park),
  the North Beach playground (Joe DiMaggio), the Park Presidio extension,
  Balboa Park (the House of Refuge tract), Lincoln Park (the City Cemetery's
  1892 condemnation, the 1894 Japanese section, the 1908 removal order) and
  Twin Peaks (the 1906 reservoir purchase and the Burnham Bungalow); on
  address pages, the Almshouse and Relief Home at 375 Laguna Honda, the 1872
  City and County Hospital at 1001 Potrero, the playground land under the Hall
  of Justice at 850 Bryant, the old Hall of Justice at 750 Kearny, the pumping
  station lot at 100 Townsend, the Park Branch Library lot at 1833 Page and the
  1905 main-library block, now 135 Van Ness.
  Learned: (1) the section is an address book of *land*, not buildings — an
  entry's bounds name four streets, and a park's place page or a whole-block
  parcel (135 Van Ness is parcel 0815001, all of Western Addition Block 73) is
  what they fit; single lots bought for a park (Telegraph Hill, 1905-06; the
  Park Lane Tract lots for the Ashbury tank) were not placed, because their fit
  to today's lots is a guess. (2) Seller names sit between the date and the
  price in every purchase line, so a reader's quote has to skip them; brief
  readers to quote the clause after the name. (3) Pioneer Park's donors are
  1876 public figures (Hearst, Mills, Sloss, Coleman) and were named; every
  other private party was not. (4) The fire-lot batch's descriptions opened
  "The city's 1909 inventory of its property put…", naming the source on four
  pages; reworded here, and check.py's source-voice pattern does not catch a
  possessive determiner or the verb "put".)
- **Checked 2026-12-01:** FY1914-15 to 1916-17 (`munisanfrancisco64`-`66sanfrich`)
  have no City Architect building list: the Bureau of Architecture appears
  only as salary and budget lines, and the one narrative credit (John Reid
  Jr.'s Noe Valley Branch Library, 1916) is already on its page. Nothing
  further to take from those volumes.
