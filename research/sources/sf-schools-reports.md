# sf-schools-reports — Annual Reports of the San Francisco public schools (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-schools-reports-<year the fiscal year ends>`, e.g. `sf-schools-reports-1926`.
>
> - **Kind:** annual reports of the Superintendent / Board of Education (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — one OCR file per volume, reachable only item by item.
> - **Coverage:** 1924-25 to 1928-29 and 1929-30 to 1930-31 read; 1936, 1947-55 and 1955-67 skimmed for building sections (little that is new); 1904-1917 volume: the 1908-09 list of schools lost in April 1906 read (5 site-history facts on 4 pages, batch `losses-1906`); 1870-1897: the New School Houses sections and the 1896-97 property list read (16 facts on 12 pages, batch `school-reports-1870-1897`); the rest of 1854-1917 downloaded, skimmed only.
> - **Local corpus:** `research/corpora/sf-schools-reports/` (IA `_djvu.txt`, 48 items)

> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The annual reports of the San Francisco public schools: the
  Superintendent of Public Schools' reports (1858-1891), the *Annual Report
  of the Public Schools of the City and County of San Francisco* (1892-1929),
  the superintendent's reports of 1930 and 1936, the *School Progress Report*
  1947-55 and the *Report of the San Francisco Public Schools* 1955-67. For
  buildings, the useful parts are the yearly lists of new school buildings:
  before 1906 with contractor, Board of Education architect (Thomas J. Welsh
  in the 1880s), contract price and acceptance and dedication dates; in
  1924-26 the Bureau of Architecture's own report, reprinted, with every
  contract let, its cost and a description of the building; in 1926-29 the
  buildings completed and begun with their costs.
- **Where:** Internet Archive, SFPL collection: `annualreportofsu<year>sanf`
  (1858-1891), `annualreportofpu<year>sanf` (1892-96),
  `annualreporto18971903sanf`, `annualreporto19041917sanf`,
  `annualreporto19241929sanf`, `sanfranciscopubl1930sanf`,
  `sanfranciscopubl1936sanf`, `schoolprogressre1947sanf`,
  `reportofsanfran<years>sanf` (1955-67). Download
  `https://archive.org/download/<id>/<id>_djvu.txt`; cite
  `https://archive.org/details/<id>`.
- **How to get at it:** grep the volume for "BUREAU OF ARCHITECTURE",
  "contracts were awarded", "Buildings Completed", "Projects Begun", and
  (pre-1906) "erected during the year" and "contract price"; read the section
  by hand. `/mnt/project-files/sf-schools-bulletin/curate_reports.py` writes
  the findings and page entries.
- **What is actually usable:** "Alamo School: Location: Clement Street
  between 22nd and 23rd Avenues; elementary school of twenty-four (24) class
  rooms … faced with brick and ornamented with architectural terra cotta"
  with the contract price; completion costs by fiscal year.
- **Cautions:**
  - Dates are fiscal years (July-June). Date a fact to the year the fiscal
    year ends, with the fiscal year in the text.
  - Several 1920s schools have since moved or been renamed (Douglas-Everett
    opened as Sanchez; Le Conte is now Leonard R. Flynn; the 1925 Francis
    Scott Key addition was on the old site between Irving and Judah). Place
    by the bounding streets the report gives, not by today's school name.
  - Teachers and principals are named throughout and are left out.
  - The pre-1906 sites are mostly no longer schools; placing them needs the
    parcel the street description fits, and most will have no page.
- **Citation label:** "Annual Report of the Public Schools of San Francisco,
  fiscal year 1925-26" with the item URL and the section in the locator.

- **Verified:** 2026-11-29 (1924-29 volume: 28 findings, 24 published on
  20 pages, 4 held (Cabrillo, Hawthorne, Guadalupe annex, E. R. Taylor).
  They include the contracts for the High School of Commerce wings, the
  new Mission High School, Galileo's additional units with their observatory
  dome, Alamo, Le Conte, Alvarado, Lafayette, Edison, West Portal and the
  Douglas-Everett (Sanchez) school, and the Commerce athletic field on the
  block where Davies Symphony Hall now stands.) Same day, the 1929-31
  volume (`sanfranciscopubl1930sanf`): 6 published on 6 pages (Balboa's
  second unit, Roosevelt's Indian-pattern brick and cost, Aptos, James Lick,
  West Portal, Girls High's 1931 wing). The 1936 report is mostly the Sunshine
  School controversy and Field Act repairs; the 1947-55 *School Progress
  Report* lists the 35 projects of the 1948 bond program with locations but no
  architects or costs; the 1955-67 reports give project status tables. None
  of those three was worth a pass.
- **1906 losses (2026-11-29):** the 1908-09 report, inside `annualreporto19041917sanf` (about line 23600), lists the 30 school buildings destroyed by the fire or damaged by the earthquake, each with block, construction, year and cost. Only blocks that are still the same school's lot are placed (Jean Parker's synagogue-turned-school, Hancock 1866, Adams 1875, Girls' High 1892 and its razing). The list gives blocks, not lots: leave entries whose school moved or whose corner is not given.
- **1870-1897 (2026-11-30):** the yearly *New School Houses* sections
  (1870, 1875, 1878, 1879, 1881, 1882, 1888, 1889, 1893; find them with
  `grep -n -i "situated on\|contract price"`) give each new building's
  builder, architect, contract price and acceptance date. The key to placing
  them is the 1896-97 report's *Names and Locations of Schools and
  Description of School Property* (`annualreporto18971903sanf`, about line
  3030, pp. 44-51): every school with its lot (block and size), building,
  year built and cost. Schools were renamed often (Sanchez Street Primary
  became Everett, Spring Valley Primary became Sherman, the Tyler Street
  School Golden Gate, the Point Lobos School's building Sutro, Noe and
  Temple James Lick), and the list's year and cost tie a report's building to
  its later name. 16 facts on 12 pages that are still schools on the same
  site, as site history. Most other sites are no longer schools; the batch's
  `coverage.remaining` lists them. Script and reading files in
  `/mnt/project-files/sf-schools-reports-pre1906/`.
