# dpw-annual-reports — Department of Public Works annual reports, Bureau of Architecture sections (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `dpw-annual-report-<year of the item>`, e.g. `dpw-annual-report-1955`.
>
> - **Kind:** city department annual reports (scanned, Internet Archive OCR) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high — 1 MB OCR files in the SFPL collection; the completion dates and costs of individual city buildings are not online elsewhere.
> - **Coverage:** Bureau of Architecture sections of the 1948-1974 items read for new buildings, reconstructions and the larger remodellings (the 1960s and 1970s narratives through a sentence filter, `sentences.py`); 53 facts on 49 pages. The 1966-78 volumes were then read beyond the firehouses (`curate2.py`, batch `public-works-1966-1978`): 31 more facts on 31 pages, among them recreation buildings, park places and the Bureau of Engineering's mini-park lists. The later reports (`annualreportdep1978sanf_0`, `annualreportdep1982sanf_0`, `annualreportdep1995sanf_0`, `annualreportdepa1998sanf`, `annualreportdepa2002sanf`; each binds several fiscal years, found by the 'JUNE 30, 19xx' cover lines) give yearly highlights: `curate3.py`, batch `public-works-1979-2006`, 23 facts on 23 pages (Golden Gate Park restorations of the 1980s, the Police Academy conversion, the Beach Chalet's 1996 restoration, the 1990s fire-station bond work, 1999 playground rebuilds). The two items between them, `annualreportdep1989sanf_3` (FY1988-89 to 1991-92) and `annualreportdep1992sanf_0` (FY1992-93 to 1994-95), first passed over as earthquake planning, hold project notes too: `curate4.py`, batch `public-works-1988-1995`, 9 facts on 9 pages (the 1987 police-bond stations, the 1001 Polk homeless centre, 1660 and 1680 Mission as city offices, the Tenderloin Children's Playground, the Temple of Music's centennial repairs). The School Facilities Division's status lists of the 62 'unsafe' pre-1933 schools rebuilt to the Field Act (as of June 30, 1974, 1975 and 1976; the FY1975-76 report is bound at the back of `annualreportofd1974sanf_0`) date each school's completion: `curate5.py`, batch `unsafe-schools-1974-1976`, 14 schools on pages (most school parcels have no page). The fiscal 2010-11 to 2012-13 item (`annualreportdepa2010sanf`) read whole on 2026-12-20, batch `public-works-2010-2013`; with it every DPW annual report on the Internet Archive is read.
> - **Local corpus:** `research/corpora/dpw-annual-reports/` (IA `_djvu.txt`, gitignored; the 1978-2002 items, the Bureau of Engineering reports 1915-43 and the 2013-14 report too)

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
- **1966-78 beyond the firehouses:** `curate2.py` holds health centres (Bayview, 1967), the Southeast police station's 1973 reopening at 2300 3rd Street, the Ocean View recreation centre's rehabilitation after a gym fire (1972), the de Young's Asian Wing (1966), the Palace of Fine Arts' final cost (1968), recreation-building alterations and fires of 1976-78 (Sharon Building, Herz, St. Mary's), and the mini-parks completed by mid-1971 (Table I) and mid-1973 (21 complete). The 1973 mini-park cost column cannot be paired with its names with confidence (the OCR splits it), so no costs are given. Place pages with no parcel (Potrero Hill and Prentiss mini-parks) cannot carry a finding. Source ids follow the item year (`dpw-annual-report-1972`, `-1976` for fiscal 1976-77, `-1977` for 1977-78).
- **Bureau of Engineering reports, 1915-1943, and the 1944 item:** the Bureau of Engineering's own reports are IA items `annualreportbu19151920san`, `reportofbureauof19211924s`, `reportofbureauof19241925s` to `reportofbureau19281929san` (one a year), `annualreportofbu19301931s`, `annualreportofbu19321934s`, `annualreportofbu19341935s` and `annualreportofbu19391943s`. Their buildings are few: the Municipal Railway's two car barns (Geary at Presidio, and Potrero at 17th and Hampshire), the high-pressure system's reservoir and pumping stations, sewage pumping stations, beach comfort stations, City Hall. The rest is streets, sewers, bridges and Hetch Hetchy with its camps; filter out Hetch Hetchy before reading. `annualreportofd1944sanf_0` binds fiscal 1943-44 to 1946-47. The war years are repairs and portable classrooms. The 1946-47 Bureau of Architecture table "Work under preparation" names the architects appointed for postwar schools and firehouses, but not their sites. Read with a sentence filter (`sent.py`: a completion or construction verb plus a building noun, Hetch Hetchy dropped). Batch `engineering-1915-1947-and-2013`, 13 facts on 10 pages. Source ids: `dpw-engineering-report-<first fiscal year of the item>`, plus `dpw-annual-report-1944`.
- **Cautions (engineering reports):** the 1915-20 item binds five yearly reports. Date a fact by the fiscal-year heading it falls under, not by the item. A statement of bond expenditures dates its rows to that year, but it never gives a site. The reports name buildings, not addresses ("the Butler Building", "Pumping Station #1", "the Potrero Car Barn"). Place each one through another source or the page's own record, and say which in `resolution.method`.
- **The 2013-14 report** (`annualreportdep2013sanf_0`; `annualreportdepa2013sanf` is the same report scanned again) is a glossy highlights book. It covers Palega Playground's reopening (November 2013), Glen Canyon Park's playground (March 2014), the North Beach Branch Library (May 2014; no page), Fire Station 44 (already on its page) and the Public Safety Building (no page).
- **The fiscal 2010-13 item** (`annualreportdepa2010sanf`, 352 leaves; the IA search lists it as "2010") binds three yearly reports in one scan: FY2010-11 (leaves to about n100), FY2011-12 (to about n180) and FY2012-13 (the rest). They are glossy narrative books, not tables. FY2010-11 and 2011-12 run by bureau; FY2012-13 ends with one-page **project sheets** (n266-n288) that print `Location`, `Schedule` ("Opened August 2013"), `Budget`, `Project Team` and `Contractor`, the densest part of the item: the street address, the opening month, the cost and the builder on one leaf. Cited by fiscal year as `dpw-annual-report-2010`, `-2011` and `-2012`, with the leaf (`archive.org/details/annualreportdepa2010sanf/page/n<leaf>`); the item's printed page numbers restart in each year and are not reliable, so find a passage's leaf through `_hocr_pageindex.json.gz` and `_hocr_searchtext.txt.gz`.
- **Cautions (2010-13):** the branch-library reopenings it reports were already on their pages to the day, from the Library Commission minutes; take only what the minutes lack (who designed a branch, the Bayview branch's opening, architect and builder). A sheet's address can differ from the place page's by a few numbers on the same block (Sunset Playground: 2225 Lawton on the sheet, 2201 on the place page); match by the block the sheet describes. "Fiscal year 2010-11" is not a date: write it `2010–2011`, never `2010-11`, which every reader and renderer takes for November 2010 (one entry shipped that way to the working tree before `check.py` was taught to refuse it). Named artisans (the ceiling restorers at the Anza branch) are builders' credits; individual consultants (a playground consultant) and staff were left out.
- **Left:** new buildings with no page (see the findings file's coverage
  note: 1948-bond schools such as Ulloa, Miraloma, Hillcrest and Sunnydale;
  firehouses at 676 Howard, 19th and Folsom, Drumm and Commercial, 446
  Jessie); the hospital and Laguna Honda jobs. Of the engineering reports, only the sewage pumping stations, comfort stations and the Richmond-Sunset plant are left, all unplaceable without an address. The other DPW reports on IA after 2006 are unread (2013-14 aside).
- **Verified:** 2026-11-30: the Bureau of Engineering reports of 1915-16 to 1942-43 (11 IA items), the 1944 item (fiscal 1943-44 to 1946-47) and the 2013-14 report. The sentence filter found 644 sentences; 18 findings were written, 13 published on 10 pages and 5 left unresolved for want of a page or an address. Earlier, 2026-11-29 (53 facts on 49 pages: completion dates and costs
  of the 1952 bond's new firehouses, 23 December 1955 to 1961, and its eleven
  reconstructions; the 1964 bond's Engine 28 and 43 houses; Engine 36's 1973
  station; the Sansome Street house that replaced Drumm Street; the Parkside
  and Potrero branch libraries; 1948 and 1956 bond school work.)
- **Verified:** 2026-12-20 (`annualreportdepa2010sanf`, fiscal 2010-11 to 2012-13, read whole: the narrative through a paragraph filter for completions, openings, demolitions and toppings-out, and the FY2012-13 project sheets by hand. 35 findings: 24 published on 23 pages (the Bayview branch's February 2013 opening with THA Architecture and KCK Builders; the Ortega branch designed in house; the Visitacion Valley branch's opening; the Betty Ann Ong Chinese Recreation Center's topping-out and 14 July 2012 opening; the 2008 parks-bond work at McCoppin Square, Lafayette Park, Fulton, Cayuga, Sunset, Mission and Cabrillo playgrounds; Laguna Honda's December 2010 move; 525 Golden Gate's completion; the Palace of Fine Arts' last phase; the carousel plaza; Heron's Head Park's 1999 opening), 5 declined as already on the page (five branch reopenings, the Chinatown façade), 6 unresolved for want of a page (1011 Turk, One South Van Ness, Pier 27, Pier 36, the new General Hospital, the Public Safety Building). Learned: the project sheets are the item's best leaves; the fiscal-year date trap above.)
