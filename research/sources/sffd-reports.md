# sffd-reports — San Francisco Fire Department histories and station studies (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sffd-reports-<year>`, e.g. `sffd-reports-1969`.
>
> - **Kind:** department history and consultant's station study (scanned, Internet Archive OCR) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high — scanned city reports in the SFPL collection.
> - **Coverage:** the 1967 *Historical Review, 1849-1967* and the 1969 Gage-Babcock station study read whole; all 16 of the Board of Fire Commissioners' reports on IA (1869, fiscal 1880–85, 1887, 1889, 1891–92, 1894–95, 1899–1901) read for the firehouses and, earlier, for the fire statements. Nothing structural left on IA.
> - **Local corpus:** `research/corpora/sffd-reports/` (IA `_djvu.txt`)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** `sanfranciscof18491967sanf` is the department's own narrative
  history to 1967: the drill towers, the Central Fire Alarm Station (1915), the
  1952 and 1964 firehouse bonds, the training centre at Folsom and 19th (1954),
  the Pioneer Memorial Museum at 655 Presidio (1964) and the headquarters at
  260 Golden Gate (1967). `studyoffiredepar1969gage` is a consultant's study
  whose Tables 4 and 5 (pp. 76-80) give every one of the 47 stations of 1969:
  address, companies housed, year built and remodelled, bays, dormitory,
  ground-floor area, storeys and condition.
- **Getting at it:** `https://archive.org/download/<id>/<id>_djvu.txt`. Table
  4's columns come out of the OCR in reading order (station, address,
  companies, year, lot area); transcribed by hand in
  `/mnt/project-files/sffd/T.py`.
- **Fire statements (measured 2026-11-25):** ten of the Board of Fire
  Commissioners' reports (1882-1895 fiscal years) carry a statement of every
  fire: date, alarm box, street address, occupancy, frame or brick, cause and
  loss (the facing page also names owners; leave them out). The page images
  read cleanly (`page/n<leaf>_w1400.jpg`; leaves found from `_djvu.xml` by
  searching for "OCCUPIED"). But across all ten years only about 16 rows give
  a street number that has a page today outside the 1906 burn and the
  renumbered districts, and most are trivial (a woodshed, a $10 loss) at
  buildings the roll dates only to its 1900 placeholder. On 2026-11-26 Stan
  asked for them anyway: 14 rows in the Mission and Eureka Valley read from the
  images (`fire-statements-1883-1895`, `/mnt/project-files/sffd/fires.py`),
  cause and loss matched row by row from the facing page and left out where
  the rows did not line up. Each is written as the building then at the
  address. Pacific Heights and Hayes Valley rows were left alone for the 1909
  renumbering.
- **Board reports, the firehouses (read 2026-11-29, `board-reports-1869-1901`):**
  the Chief Engineer's roster gives every company's location — block faces
  ("Washington, between Broderick and Baker") to 1895, street numbers from the
  1899 report on (1894–95 give numbers only downtown). Around it: new houses
  built that year (1899), real estate bought (1899, 1901, with lot
  dimensions measured from a corner), the expenditure recapitulation (FY1883
  and FY1894 itemise the house built, with its cost), recommendations and
  the board's list of houses needing replacement (1899, 1901), and the
  carpenter's and plumber's reports (1899; repairs, mostly trivial). Leaves
  are not cited; the locator is the section plus the line in the
  `_djvu.txt`.
- **Numbers moved between the 1895 and 1899 rosters**, a decade before the
  1909 renumbering: Pacific Avenue 1616→1648 and Oak 1120→1152 (both +32),
  McAllister 1017→1007, Post 1815→1819, Bush 412→410, California 1315→1317.
  The 1899–1901 numbers equal today's at every firehouse other sources
  identify (3022 Washington, 1152 Oak, 1348 Tenth Avenue, 117 Broad, 1648
  Pacific, 1458 Valencia, 3160 16th), so those three rosters can be trusted
  as modern numbers **where the company's house is independently known**; an
  1891–95 number cannot.
- **A measured lot beats the roster number.** Engine 35's brick house of
  1899–1900 is "No. 38 Bluxome" in the roster, but the lot the 1899 report
  measures (50 ft, 250 ft southwest of Fourth, 120 deep) is today's 36
  Bluxome (3786039), still a firehouse; today's 38 is the next parcel.
  The page at 38 Bluxome carries Engine 35 entries from the Central SoMa
  context statement that probably belong to 36.
- **House numbers are not company numbers for new houses.** The 1899 report
  calls the Holly Park house "Engine House No. 35" and the Bluxome one "No.
  36", but Engine *Company* 32 moved into the first and Engine Company 35 into
  the second. Describe a new house by the company the roster puts in it.
- **Mostly gone.** Of 50 numbered roster addresses, 29 are not in EAS today
  (the 1906 burn, Civic Center, and lots absorbed or renumbered — 2547 Folsom,
  317 Duncan, 2117 Filbert, 3050 17th and 1009 Tennessee among them), and most
  of the rest carry later buildings.
- **Cautions:** Station numbers in 1969 are not today's. The table's year
  built disagrees with some pages' dated contracts by a year or more (460 Bush,
  100 Hoffman, 1298 Girard); where a page already dates the building, the year
  is left out of the 1969 entry. Firefighters named in the history are left
  out, as are the people they rescued.

- **Verified:** 2026-11-29 (Board reports 1869–1901 read for the firehouses:
  16 volumes, 71 findings in `board-reports-1869-1901` — 50 roster addresses
  and 21 construction, purchase and condition items — 19 placed on 8 pages,
  14 published, 5 declined as already on the page; 52 unplaced, 29 of them
  at numbers EAS no longer has.)
- **Verified (earlier):** 2026-11-25 (both documents read; 50 findings in
`fire-stations-1967-1969`, 35 published on 34 pages; 15 unresolved because
the station, the headquarters or the training centre has no page.)
