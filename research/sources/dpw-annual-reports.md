# dpw-annual-reports — Department of Public Works annual reports, Bureau of Architecture sections (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `dpw-annual-report-<year of the item>`, e.g. `dpw-annual-report-1955`.
>
> - **Kind:** city department annual reports (scanned, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — 1 MB OCR files in the SFPL collection; the completion dates and costs of individual city buildings are not online elsewhere.
> - **Coverage:** Bureau of Architecture sections of the 1948-1974 items read for new buildings, reconstructions and the larger remodellings (the 1960s and 1970s narratives through a sentence filter, `sentences.py`); 53 facts on 49 pages.
> - **Local corpus:** `research/corpora/dpw-annual-reports/` (IA `_djvu.txt`, gitignored)

- **What:** the yearly report of the San Francisco Department of Public
  Works. The City Architect's Bureau of Architecture designed or supervised
  every city building, and its section lists, by year, the work completed,
  under construction and in preparation, with costs; from the 1950s it also
  gives the status of each bond issue (1948 and 1956 schools, 1952 and 1964
  Fire Department, Laguna Honda, San Francisco Hospital, Hall of Justice,
  Steinhart Aquarium), and from 1969 photograph cards with construction
  cost, completion date and address.
- **Items:** SFPL on the Internet Archive, `annualreportofd1944sanf_0`,
  `annualreportofd1948sanf_0` (FY1947-48 to 1950-51), `annualreportofd1951sanf_0`
  (1951-52 to 1953-54), `annualreportofd1955sanf_0` (1954-55 to 1957-58),
  `annualreportofd1959sanf_0` (1958-59 to 1960-61), `annualreportofd1962sanf_0`
  (1961-62 to 1964-65), then one a year to `annualreportofd1977sanf_0`; the
  Bureau of Engineering's own reports 1929-43 are separate
  (`annualreportofbu*`). One IA item usually binds several fiscal years.
- **Method:** `/mnt/project-files/dpw-annual-reports/blocks.py` cuts the
  "WORK COMPLETED" appendices (to 1955-56); the bond-status tables and the
  photograph cards were read by hand. `curate.py` holds each fact with its
  page, the raw table row and the locator; it removes its own entries
  before adding, so it can be rerun.
- **Cautions:** the OCR splits table columns, so amounts and dates can land
  far from their names; pair them only where a subtotal checks (the 1957
  firehouse table sums exactly). The 1956 school bond table of June 1962 counts Clarendon and Jose Ortega schools complete a year before they were dedicated, so those were left out. Tables reclassify: 1325 Leavenworth is a
  reconstruction in 1957 and a new firehouse in 1958 and 1959. A "Completion
  Date" on a card can be a projection (Spring 1971 in a 1969 report); keep
  only dates the report could have known. Most of the appendix is repairs,
  painting and roofing; leave those. City staff named in the text are left
  out.
- **1960s-70s narratives:** `sentences.py FILE START END` prints the
  sentences of a volume's Bureau of Architecture section that report a
  completion, opening, demolition or fire; the section runs from the first
  "BUREAU OF ARCHITECTURE" heading to the next bureau. The 1974 item covers
  fiscal 1974-75, `annualreportofd1973sanf_2` fiscal 1973-74.
- **Left:** new buildings with no page (see the findings file's coverage
  note: 1948-bond schools such as Ulloa, Miraloma, Hillcrest and Sunnydale;
  firehouses at 676 Howard, 19th and Folsom, Drumm and Commercial, 446
  Jessie); the 1962-77 volumes beyond their firehouse tables (school bond
  status, hospital and Laguna Honda jobs, the 1969, 1972 and 1973 cards);
  the 1944 volume; the Bureau of Engineering reports.
- **Verified:** 2026-11-29 (53 facts on 49 pages: completion dates and costs
  of the 1952 bond's new firehouses, 23 December 1955 to 1961, and its eleven
  reconstructions; the 1964 bond's Engine 28 and 43 houses; Engine 36's 1973
  station; the Sansome Street house that replaced Drumm Street; the Parkside
  and Potrero branch libraries; 1948 and 1956 bond school work.)
