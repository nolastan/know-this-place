# edwards-abstract — *McCord's Edwards Abstract from Records*, the daily abstract of the Recorder's filings (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `edwards-abstract-<volume year>-n<page image>`, e.g. `edwards-abstract-1905-n609`.
>
> - **Kind:** daily legal abstract (scanned volumes, read from page images) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — one 800-leaf scan per year whose OCR is unusable; nothing indexes a building in it.
> - **Coverage:** building contracts filed January to 30 December 1905 read (the whole 1905 volume), January to December 1904 (the whole 1904 volume) January to December 1900 (the whole 1900 volume), 1908 to 1922, 5 June 1906 to 30 December 1907 (the whole 1906–07 item). No 1901–1903 volume, nor any issue of January to 4 June 1906, is scanned.
> - **Local corpus:** none committed (page images are fetched on demand)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** a daily sheet abstracting every instrument filed with the San
  Francisco Recorder. It was retired as a lead in August 2026 because its
  deeds are metes and bounds between private parties. One column was missed:
  each issue's "Miscellaneous Papers" open with **Building Contracts**: the
  contractor, the architect, the work, the lot by metes and bounds with its
  old block number, the progress payments and the total price, the day after
  filing. "Notice of Acceptances of Buildings" in the same columns gives
  completion dates. This is the record the newspapers' contract lists were
  abridged from, and it covers the months the site had none: the *Call*
  printed 10 to 50 contracts a month in 1904–5 and none from September to
  December 1905; this column has about 110 a month.
- **Where:** Internet Archive, collection
  `sfpl_mccords-edwards-abstract-from-records`; item ids are
  `mccords-edwards-abstract-from-records_<last issue date>_no-<first>-no-<last>`
  (the date in the id is the volume's END). 1905 is
  `mccords-edwards-abstract-from-records_1905-12-30_no-4130-no-4433` (800
  leaves); 1904 is `…_1904-12-31_no-3825-no-4129` (706 leaves).
- **How to get at it:** for the 1914-and-later volumes (contracts and permits) start with [`tools/edwards/vol.py`](../tools/edwards/vol.py), [`mk_assign.py`](../tools/edwards/mk_assign.py), [`crop.py`](../tools/edwards/crop.py) and [`BRIEF-1917.md`](../tools/edwards/BRIEF-1917.md): the 1917 run rebuilt the 1914–1916 runs' uncommitted scripts there; the 1915 supplement's scripts (`prep-1915.py`, `publish-1915.py`) are beside them. The 1900–1913 runs' tools are in `/mnt/project-files/edwards-abstract/`, which is not in the repository and was not mounted for the 1906 run. **The 1906 run's tools are committed:** [`tools/edwards/`](../tools/edwards/) (reader brief, merge, repeats, folding) on top of [`tools/dpb/`](../tools/dpb/README.md), which now takes another source's id and title. Start there.
  `words.py` turns the item's `_chocr.html.gz` into one row of OCR lines per
  leaf. The OCR cannot be read for content, but it finds the entries:
  `crops2.py` looks for "owner with … contractor architect" lines, groups
  them by column and cuts 1,000-pixel-wide tiles from the full-size page image
  (`https://archive.org/download/<id>/page/n<leaf-1>.jpg`; chocr leaf L is
  image n(L-1)). The tiles are read by eye into `readings-<batch>.txt`.
  `place.py` rewrites each printed lot (`E Howard 125 S 17th S 24 x 125`) in
  the pre-1909 lot engine's form and places it; `cand.py` applies the
  verdict rules; `publish.py` writes the findings file and the pages.
- **Rules this source needs:**
  - **Owners are left out of every field.** They are private individuals. A
    firm, a church, a bank or another institution is kept.
  - **A contract in the district that burned in April 1906 is not placed by
    geometry.** `cand.py` carries a generous outline of the burned district;
    135 of this batch's 443 contracts fall inside it. They are published only
    by name on a building a source says stood through the fire (the Hibernia
    Bank, the California Casket Company building, the Russian Hill summit).
  - **1905 names:** Point Lobos Avenue is Geary, Central Avenue north of Geary
    is Presidio Avenue, Howard south of 13th is South Van Ness, West Mission is
    Otis, lettered streets are the Sunset and Richmond names, "av South" are
    the Bayview streets. Hardy Place is Hardie Place.
  - **Street numbers in the Richmond are pre-renumbering** and are not used.
- **Yield (5 September to 30 December 1905):** 443 contracts read from about
  90 issues. 60 published on 44 pages (46 building facts, 14 as an earlier
  building on the lot), 70 held for parcels with no page, 135 set aside as
  burned, the rest unmeasurable (no offset printed, a re-cut block, an
  irregular lot) or in conflict with the roll.
- **1918 volume (2026-12-20):** item
  `mccords-edwards-abstract-from-records_1919-01-02_no-8037-no-8330` (1,068
  leaves, 9 January to 31 December 1918), batch `edwards-1918`, source ids
  `edwards-abstract-1918-n<page image>`. 418 contracts and 947 permits read
  from the page images by eight readers (`BRIEF-1918.md`, the 1916 run's
  tools). A war year: the permit lists run to two to five entries a day and
  many issues print no contract at all. 55 rows published as 54 entries on 54
  pages, 17 held, 92 left out because the page already had the contract or
  permit from another source, 30 folded into a building's summary entry. No
  issue for the filings of 27 August or 12 September 1918 is in the scan.
  The theater at Clement and 9th Avenue (Reid Brothers, seven contracts,
  February to September 1918) is on 745 Clement's page as site history: the
  assessor dates that parcel 2002. Readings and tools:
  `/mnt/project-files/edwards-abstract/` (`readings-1918.txt`,
  `permits-1918.txt`, `prep-1918.py`, `publish-1918.py`, `hand-1918.py`,
  `force-num-1918.json`, `out-1918/`). Before reading 1919, claim it
  ([RUNBOOK → Picking the run](../RUNBOOK.md#picking-the-run)): two sessions
  mine this source.
- **Verified:** 2026-12-20 (1918 volume: read 1,365 contracts and permits, 54 entries on 54 pages, 17 held; every published row's street checked against its page's street; every owner named in an entry checked to be a firm or an institution, three family "Bros" owners taken out).
- **1919 volume (2026-12-20):** item
  `mccords-edwards-abstract-from-records_1920-01-02_no-8331-no-8631` (1,176
  leaves, 2 January 1919 to 2 January 1920), batch `edwards-1919`, source ids
  `edwards-abstract-1919-n<page image>`. 649 contracts and 1,645 issued
  permits read from the page images by twelve readers (`BRIEF-1919.md`). 114
  entries on 114 pages, 41 held, 156 left out because the page already had
  the contract or permit from another source, 41 folded into a building's
  summary entry. The Miscellaneous Papers pages of the issues of 14 March and
  22 December 1919 are not in the scan. In this volume every page carries a
  dated running head, the issue's and the filing day's by turns, so
  `mk_sections.py`'s fronts must be thinned to one per three images. The
  cutter's tiles are unreliable from image 1036 on (the page gains a second
  list); the last three readers cut their own from the cached pages.
  **From 20 November 1919 each issue also prints "Applications for building
  permits filed with the Board of Public Works"**, with architect and
  contractor, beside the permits issued. 150 of them were read (20 November
  to 5 December and 20 to 31 December; `applications-1919.txt`) and none is
  published: the applications of 6 to 19 December are unread, and the list
  wants its own pass, in this volume and every later one. Readings and tools:
  `/mnt/project-files/edwards-abstract/` (`readings-1919.txt`,
  `permits-1919.txt`, `prep-1919.py`, `publish-1919.py`, `hand-1919.py`,
  `force-num-1919.json`, `out-1919/`). Before reading 1920, claim it
  ([RUNBOOK → Picking the run](../RUNBOOK.md#picking-the-run)).
- **Verified:** 2026-12-20 (1919 volume: read 2,294 contracts and issued permits, 114 entries on 114 pages, 41 held; every published row's street checked against its page's street; every owner named in an entry checked to be a firm or an institution).
- **The 1920 volume** (batch `edwards-1920`, read 2026-12-20/21): item
  `mccords-edwards-abstract-from-records_1920-01-03_no-8632-no-8931` (the
  item's date is misnamed; issues No 8632 to 8931, 3 January to 31 December
  1920, 1,270 leaves). The three lists sit in a "Building News" block, often
  continued on page seven. Read from the page images by 16 readers: 653
  contracts, 2,248 permits issued and 2,342 applications for permits, every
  issue. **The applications are used for the first time:** each is joined to
  the issued permit for the same job (same site, or same cost and a like
  site, within 150 days; 1,591 joined), so a permit's entry can name the
  architect and contractor the application gave; the 751 applications with
  no permit found are rows of their own, worded "An application for a
  building permit was filed". 3,652 rows in all: 122 entries on 122 pages,
  23 held for parcels with no page, 190 already on their pages from the
  *Building and Engineering News* or another source, the rest not measured
  to one parcel or not matching the roll year. Not in the volume: the lists
  for the documents of 3 April (two pages of No 8709 are missing from the
  scan), 22, 27, 28 and 29 April, 11, 18, 24, 26 and 28 May, 3 June, 8 and
  21 September; several pages are cut at the scan's edge (images 300, 312,
  554, 660, 668, 886, 1007, 1215). Two placements were corrected by hand:
  the fifteen-storey office building at the NW corner of Montgomery and Pine
  goes on 315 Montgomery (the engine's point fell in 555 California's
  parcel), and a permit printed at the NE corner of Montgomery and
  Washington for the Montgomery Block's proprietors was left unpublished
  (that corner is the Columbus Savings Bank). Tools in
  `/mnt/project-files/edwards-abstract/` (`readings-1920.txt`,
  `permits-1920.txt`, `applications-1920.txt`, `join-apps-1920.py`,
  `prep-1920.py`, `publish-1920.py`, `hand-1920.py`, `force-num-1920.json`,
  `out-1920/`). The 1919 applications (20 November on) could be joined the
  same way. Before reading 1921, claim it.
- **Verified:** 2026-12-21 (1920 volume: read 5,243 contracts, permits and applications, 122 entries on 122 pages, 23 held; every published row's street checked against its page's street; every firm named as filing an application or taking a permit checked to be a firm or an institution; entries on vacant or placeholder-year parcels checked by hand).
- **The 1921 volume** (batch `edwards-1921`, read 2026-12-21 to 31): item
  `mccords-edwards-abstract-from-records_1922-01-03_no-8933-no-9233`
  (issues No 8933 to 9233, 3 January to 31 December 1921, 1,414 leaves).
  Each issue carries one "Building News" band, normally on its last page,
  with the applications, the permits issued and the contracts in that order.
  Read from the page images by 18 readers working straight from the pages
  (no pre-cut tiles): 609 contracts, 2,813 permits issued and 2,820
  applications, every issue. Applications are joined to their permits as in
  1920 (2,209 joined; 611 applications alone). 4,033 rows in all: 141
  entries on 141 pages, 56 held for parcels with no page, 245 already on
  their pages from another source, the rest not measured to one parcel or
  not matching the roll year. No issue on the holidays (12 and 22 February,
  30 May, 4 July, 5 and 9 September, 12 October, 11 and 24 November, 26
  December). The inner edge of many band pages is lost in the binding, so
  the day of an applications heading is often taken from the permits heading
  beside it, and some names and figures in the gutter column are marked
  doubtful in the readings; several issues are bound out of page order, and
  permits headings are sometimes misprinted "filed with" for "issued by".
  One placement was withdrawn by hand (gravel bunkers on a parcel whose roll
  year is the 1900 placeholder). Tools in
  `/mnt/project-files/edwards-abstract/` (`BRIEF` and readers' files in
  `out-1921/`, `readings-1921.txt`, `permits-1921.txt`,
  `applications-1921.txt`, `join-apps-1921.py`, `prep-1921.py`,
  `publish-1921.py`, `hand-1921.py`, `force-num-1921.json`). Before reading
  1922, claim it.
- **Verified:** 2026-12-31 (1921 volume: read 6,242 contracts, permits and applications, 141 entries on 141 pages, 56 held; every published row's street checked against its page's street; every firm named as filing an application, taking a permit or owning the work checked to be a firm or an institution; entries on vacant or placeholder-year parcels checked by hand).
- **The 1922 volume** (batch `edwards-1922`, read 2026-12-31): item
  `mccords-edwards-abstract-from-records_1922-12-30_no-9234-no-9531`
  (issues No 9234 to 9531, 4 January to 30 December 1922, 1,674 leaves).
  One "Building News" band an issue, as in 1921. Read from the page images
  by 22 readers working straight from the pages: 1,156 contracts, 4,516
  permits issued and 4,249 applications, every issue in the scan.
  Applications are joined to their permits (3,206 joined; 1,043 applications
  alone). 6,715 rows in all: 292 entries on 292 pages, 152 held for parcels
  with no page, 441 already on their pages from another source, the rest
  not measured to one parcel or not matching the roll year. No issue on the
  holidays (13 and 22 February, 30 May, 4 July, 4 and 9 September, 12
  October, 7, 11 and 30 November, 25 December); the issue of 29 August is
  absent from the scan, the issue of 13 June prints lists dated the 12th,
  and those of 23 and 24 October print no permits lists. The same binding
  losses as 1921 (gutter column, headings, pages out of order); some
  contracts are printed twice in different issues. Permits for signs and
  marquees are not published. Withdrawn by hand: a lot of flats on Hemway
  Terrace that falls in the university campus parcel, altered stores on the
  corner that is now the federal building parcel, and a corner with three
  permits that cannot be told apart. Tools in
  `/mnt/project-files/edwards-abstract/` (`BRIEF` and readers' files in
  `out-1922/`, `readings-1922.txt`, `permits-1922.txt`,
  `applications-1922.txt`, `join-apps-1922.py`, `prep-1922.py`,
  `publish-1922.py`, `hand-1922.py`, `force-num-1922.json`). Before reading
  1923, claim it.
- **Verified:** 2026-12-31 (1922 volume: read 9,921 contracts, permits and applications, 292 entries on 292 pages, 152 held; every published row's street checked against its page's street, the few that differ being through lots and site-history parcels; every firm named as filing an application, taking a permit or owning the work checked to be a firm or an institution; entries on large, late-built or placeholder-year parcels checked by hand).
- **Claimed (2026-12-31):** batch `edwards-1923a` (the first 1923 volume, `mccords-edwards-abstract-from-records_1923-07-02_no-9533-no-9684`, issues No 9533 to 9684), by the project thread "Run Fable research continuously", branch `claude/project-thread-6r2w5x`.
- **Open:** the Notices of Acceptance; the issues of 2 January to 1 May 1907 (leaves about 585–977, overlapping the *Daily Pacific Builder*'s 1907 reel) and the 1923–1930 volumes (they overlap the newspaper and trade-weekly runs); issues whose contract column the OCR
  missed entirely. `crops2.py` also misses a column's first entry when its
  "contractor" and "architect" fall on different lines; check each tile's
  top against the heading and recut with `crop1.py`.
- **Yield (20 May to 2 September 1905):** 585 contracts read; 74 published on
  57 pages (55 building facts, 19 site-history), 84 held, 171 set aside as
  inside the burned district. Named survivors of the fire were placed by name:
  the Chronicle annex, the Fairmont, the Shreve and Whittell buildings, the
  Butler (Union Square) Building, the St. Francis addition, the Bekins
  warehouse, the California Casket building and Sacred Heart Church. One page
  entry summarises a building's many trade contracts where there were more
  than three.
- **Yield (January to 19 May 1905):** 709 contracts read, backwards from 19
  May; 74 published on 74 pages (47 building facts, 27 site-history), 133
  held, 190 set aside as inside the burned district. Placed by name: the
  Monadnock Building, the Columbus Savings Bank, the Century Club, the
  Hibernia Bank's 1905 enlargement, St. John's Presbyterian Church, and more
  contracts for the Fairmont, the Shreve Building, the Butler Building, the
  St. Francis, Bekins and the California Casket building. Renamings met:
  Ridley and 13th west of Market are Duboce, Tremont Avenue is Downey, South
  Broderick is Buena Vista Terrace, Deeth is Cornwall, 13th Avenue and I
  Street are Funston and Irving, Lilly is Lily.
- **Yield (late August to December 1904):** 452 contracts read; 42 published
  on 40 pages (23 building facts, 19 site-history), 61 held, 140 set aside as
  inside the burned district. Cited as `edwards-abstract-1904-n<page image>`.
  Placed by name: the Atlas Building, the Flood Building, the Merchants'
  Exchange, the Hibernia Bank's additions, the Fairmont's plumbing, the
  Townsend Company's warehouse at King and 7th (Baker and Hamilton), and the
  Little Sisters of the Poor's home on Lake Street. Three contracts the *Call*
  had already put on the page were skipped. Some issues' left margin is
  clipped in the scan, so a few filing days are given to the month. Angelica
  Street is Linda, Lott is Central Avenue, Olive Avenue is Olive Street.
- **Yield (May to late August 1904):** 674 contracts read, backwards from 29
  August; 56 published on 54 pages (28 building facts, 28 site-history), 98
  held, 205 set aside as inside the burned district. Placed by name: the
  Flood Building, the Hibernia Bank's granite work, the Emporium in the
  Parrott Building, the German Hospital, the Albert Pike Memorial Temple on
  Geary (the building demolished after 1989) and the Little Sisters of the
  Poor's home. Four contracts the *Call* had already put on the page were
  skipped. Alterations given only by a street number (912 Alabama, 715
  Shotwell, 171 San Carlos and others) were left unplaced. De Long Avenue is
  Delmar, 49th Avenue is La Playa, 1st Avenue is Arguello, Howard south of
  13th is South Van Ness.
- **Yield (January to April 1904):** 576 contracts read, backwards from the
  end of April; 37 published on 36 pages (23 building facts, 14
  site-history), 98 held, 174 set aside as inside the burned district. Placed
  by name: more contracts for the Flood Building and the Fairmont (filed 24
  December 1903, printed in January) and the chapel fittings of the Little
  Sisters of the Poor's home. Two contracts the *Call* had already put on the
  page were skipped, and two that conflict with what the page records. Lotta
  Street (Sunset Heights), Clara Avenue (Eureka Valley), Garfield Avenue at
  26th and Aldine Street were not identified and stay unplaced; China Avenue
  is Excelsior, D Street is Fulton, J Street is Judah.
- **Uptake of held contracts (2026-12-04):** 28 parcels that held an Edwards
  contract and a second, distinct fact (a later permit in *Building and
  Engineering News*, *Building and Industrial News* or the *Daily Pacific
  Builder*, a Redevelopment Agency sale or appraisal, a neighborhood paper,
  or a second contract after the first builder gave up) were given pages:
  31 Edwards contracts and 25 facts from the other sources published. Each
  weekly entry was read against its page image first; three turned out to
  belong elsewhere (Alameda, Seventh Street, the next lot). Trade contracts
  for one building are folded into the main contract's entry. A parcel whose
  only held facts are one building's contracts, or the same contract in the
  *Call*, stays held. Tools in `/mnt/project-files/edwards-uptake/`.
- **Yield (the 1900 volume, `…_1900-12-31_no-2610-no-2912`, 632 leaves):** 846
  contracts read, January to December 1900; 54 published on 54 pages, 90
  held, 312 set aside as inside the burned district. Cited as
  `edwards-abstract-1900-n<page image>`. This volume prints the contract's own
  date, so entries read "building contract dated …". Two rules are new.
  The assessor's year 1900 is a placeholder, so a new building on a lot whose
  roll year is 1900 is published as that building. Where the roll year is
  1903 to 1911 the roll neither confirms nor rules out the 1900 building, so
  the entry says only "On this lot:" and the method note says so. Placed by
  name or by the page's own record: the Kohl (Hayward) Building, Calvary
  Presbyterian Church at Fillmore and Jackson, the Ghirardelli warehouse on
  North Point and the Geneva car house. Thirteen contracts the *Call* had
  already put on the page were skipped. "Av South" streets are the Bayview
  names (15th is Hudson, 20th is Thomas), Santa Clara is 17th.
- **Placeholder-year recheck (2026-12-04):** the 1904 and 1905 batches had set
  aside every new building on a lot whose assessor year is 1900 as a conflict
  with the roll. 1900 is the roll's placeholder, so those rows were taken up
  again: 46 main contracts published on 46 pages, 14 trade contracts for the
  same buildings noted and not entered, 18 left out because the page already
  has the contract from a newspaper list, and three left out because the
  page's own record does not fit (485 34th Avenue, 1426 Haight, 4144 18th).
  Tool: `placeholder-uptake.py`.
- **Uptake of held 1900 contracts (2026-12-04):** nine parcels that held a
  1900 contract and a second, distinct fact (a later permit in a building
  weekly or the *Daily Pacific Builder*, a *Bay Area Reporter* item, a
  Planning Commission decision) were given pages: 9 Edwards contracts taken
  up (a tenth, a trade contract, is folded into the main entry) and 9 other facts.
  The six weekly entries were read against their page images first; one cost
  was wrong in the OCR ($450, not $4,511) and one contract ran on to the next
  page. Parcel 1248043 has no address row and stays held. Parcels whose
  second fact is the same contract in the *Call* stay held. Tools in
  `/mnt/project-files/edwards-uptake/r2/`.
- **January to June 1909 volume (2026-12-04):** IA item
  `mccords-edwards-abstract-from-records_1909-06-30_no-5322-no-5471`, source ids
  `edwards-abstract-1909-n<page image>`, batch `edwards-1909a`. From 1909 each
  issue also prints "Building Permits of the Value of $1000 and Over Issued by
  the Board of Public Works", and both lists were read: 1,349 contracts and
  1,323 permits. A permit gives the work, the lot and the estimated cost, not
  the builder. Everything the volume says of one lot goes into one page entry:
  the general contract, the trade contracts and the permit. 188 entries were
  published on 188 pages (302 rows), 220 contracts are held for a page, and
  374 rows were left out because the page already has the 1908-09 contract
  from the *Call* or another list. Alterations to a building since replaced,
  and alterations under $2,000, were dropped. The burned-district rule no
  longer applies after April 1906. The 1909 street names are renamed before
  placing (A to D streets in the Richmond, H to W in the Sunset, the "South"
  avenues of the Bayview, Point Lobos, Dupont, Railroad Avenue, East Street).
  Page image 593 is bound upside-down. Seven issues print no permit list that
  could be found. Fourteen rows printed with a street number and a matching
  page were not placed by number and stay unpublished. Tools: `prep-1909.py`,
  `publish-1909.py` and `hand-1909.py` in `/mnt/project-files/edwards-abstract/`.
- **Uptake of held 1909 contracts (2026-12-04):** twelve parcels that held a
  1909 contract and a second, distinct fact (a Legacy Business entry, a
  Planning Commission decision, a Redevelopment Agency sale sheet, a *Bay Area
  Reporter* item, an 1893 *Call* contract, a later permit in a building weekly
  or an earlier contract in the *Daily Pacific Builder*) were given pages: 13
  Edwards contracts and 11 other facts. Three trade contracts are folded into
  the main entry and one *Call* repeat is noted. The three weekly entries were
  read against their page images (one cost was unreadable in the OCR: $875).
  136 Palm Avenue stays held (roll year 1920, a 95% fit). The same change
  corrects the kind of 111 held 1909 contracts that the "all work except …
  fixtures" wording had marked as alterations, and removes eight owner names
  that are estates or may be private partnerships. Tools in
  `/mnt/project-files/edwards-uptake/r3/`.
- **July to December 1909 volume (2026-12-04):** IA item
  `mccords-edwards-abstract-from-records_1909-12-31_no-5472-no-5623`, source ids
  `edwards-abstract-1909b-n<page image>`, batch `edwards-1909b`. Every issue
  from 1 July to 30 December was read: 1,071 contracts and 1,141 building
  permits, 179 page entries, 194 held. About two dozen issues print no permit
  list, and the scan cuts a column on 3 September and 26 October. `prep-1909.py`
  renames every "Central av" to Presidio Avenue, which is wrong south of Geary
  (that part is still Central Avenue); those rows are set right in
  `overrides-1909b.json`. Tools: `prep-1909b.py`, `publish-1909b.py` and
  `hand-1909b.py`.
- **July to December 1911 (2026-12-05):** IA item
  `mccords-edwards-abstract-from-records_1911-12-30_no-5925-no-6225` (the whole
  year in one item), images 620-1208, source ids `edwards-abstract-1911-n<page
  image>`, batch `edwards-1911`. Every issue from 1 July to 30 December was read:
  957 contracts and 987 building permits, 96 page entries, 93 held. 318 rows are
  not entered because the page already has the same filing from the *Daily
  Pacific Builder*, the *Call* or *Building and Industrial News*, which all
  printed the Recorder's 1911 contracts. The automatic column cutter missed
  sections headed in the singular ("Building Contract"): check the OCR's
  headings against the tiles (12 pages were recut by hand). Two scans cut the
  left edge of a column (images 1072 and 1146); doubtful readings carry a `?`.
  Tools: `prep-1911.py`, `publish-1911.py`, `hand-1911.py`, `BRIEF-1911.md`
  (the readers' brief).
- **January to June 1911 (2026-12-05):** images 1-619 of the same item, batch
  `edwards-1911a`, same source ids. 1,009 contracts and 1,124 permits read, 83
  page entries, 78 held; 500 rows already on their pages from the *Daily Pacific
  Builder* and the *Call*. Tools: `prep-1911a.py`, `publish-1911a.py`,
  `hand-1911a.py` (adds a REPL dict of spelling fixes applied to the text).
- **1911 Acceptances (2026-12-05):** the owners' notices that a contractor's
  work was accepted as completed, every issue of 1911 (288 issue pages):
  1,789 notices read, batch `edwards-1911-acceptances`, cited as
  `edwards-abstract-1911-n<page image>`. A completion is entered only where the
  page already carries the same contractor's 1909-11 contract for its building
  (198 entries); the rest are kept unresolved with the reason (no contractor
  printed, no page, no matching contract). Tools: `acc-1911.py prep|publish`,
  `BRIEF-ACC-1911.md`. Acceptances of the other volumes are unread.
- **1912 volume (2026-12-05):** item
  `mccords-edwards-abstract-from-records_1913-01-02_no-6226-no-6527` (the 1912
  issues; the volumes for 1913-1930 follow as one or two items a year), batch
  `edwards-1912`, source ids `edwards-abstract-1912-n<page image>`. Every issue
  of 1912 read from the page images: 2,088 contracts and 2,544 permits, 140 page
  entries, 198 held; pages that already carry an entry from the *Daily Pacific
  Builder*, the *Call*, *Building and Industrial News* or the 1911 volume are
  skipped. Tools: `prep-1912.py`, `publish-1912.py`, `hand-1912.py`.
- **1913 volume (2026-12-05):** item
  `mccords-edwards-abstract-from-records_1914-01-02_no-6528-no-6828` (the 1913
  issues), batch `edwards-1913`, source ids `edwards-abstract-1913-n<page
  image>`. Every issue read from the page images: 1,705 contracts and 2,665
  permits, 151 page entries, 155 held, about 700 already on their pages. From
  1913 the permits section prints permits of $500 and over. Tools:
  `prep-1913.py`, `publish-1913.py`, `hand-1913.py`.
- **1910 volume (2026-12-07):** item
  `mccords-edwards-abstract-from-records_1911-01-04_no-5624-no-5926` (the 1910
  issues, 3 January 1910 to 3 January 1911), batch `edwards-1910`, source ids
  `edwards-abstract-1910-n<page image>`. 2,020 contracts and 2,077 permits read
  from the page images; 200 page entries, 195 held for a page, 786 rows left
  off because the page already has the contract from the Call, the Daily
  Pacific Builder or another run. Tools: `prep-1910.py`, `publish-1910.py`,
  `hand-1910.py`.
- **July to December 1908 volume (2026-12-07):** item
  `mccords-edwards-abstract-from-records_1908-12-31_no-5169-no-5320` (issues of
  1 July to 30 December 1908), batch `edwards-1908b`, source ids
  `edwards-abstract-1908b-n<page image>`. 1,622 contracts and 1,480 permits read
  from the page images; the permit list starts in this volume (a bare list in
  July, the full "owner, site, work, cost" form from September). 117 page
  entries, 129 held; 844 rows were left out because the page already has the
  contract from the Call or another run. Tools: `prep-1908b.py` (keeps Central
  av south of Geary, the former Lott), `publish-1908b.py`, `hand-1908b.py`.
- **January to June 1908 volume (2026-12-07):** item
  `mccords-edwards-abstract-from-records_1908-07-01_no-5017-no-5169` (issues of
  2 January to 30 June 1908), batch `edwards-1908a`, source ids
  `edwards-abstract-1908a-n<page image>`. 1,336 contracts read, every issue; the
  Board of Works permit lists begin only in the last issues and were not read.
  58 page entries, 124 held; 441 rows were left out because the page already
  has the contract from the Call or another run. The Hibernia Bank
  reconstruction and the Banca Popolare (Fugazi) building are placed by name.
  Tools: `prep-1908a.py`, `publish-1908a.py`, `hand-1908a.py`.
- **The 1906 issues (2026-12-11):** item
  `mccords-edwards-abstract-from-records_1907-12-30_no-4539-no-5015`, whose IA
  `year` field reads "1906-06-05 -- 1907-12-30": the dossier had said no 1906
  volume was scanned, and the item's name (its last issue) hid it. Image leaves
  0–584 are 5 June – 31 December 1906 (issues 4539–4712); 4713 (2 January 1907)
  is on leaf 584. Batch `edwards-1906`, source ids
  `edwards-abstract-1906-n<page image>`. This is the post-fire rebuilding:
  the burned-district rule no longer applies, and the contracts are for the
  buildings that stand there now. **This scan's OCR is readable** (a 2025
  camera scan at 360 ppi, unlike the older items): names and most words come
  out, digits and lot sizes do not. It was used as a per-leaf hint for the
  readers and to find the sections; every field was read from the image. The
  heading is "BUILDERS CONTRACTS" in June 1906 and "BUILDING CONTRACTS" after,
  misprinted "BUILING"/"BUILLING" in places, so a heading search missed six
  issues the readers found by checking gaps between leaves. In June–July each
  paragraph carries a payment schedule and a Total. A few paragraphs are
  reprinted in a later issue (leaf 44 reprints 34 and 36), cancelled (leaf 434
  cancels 415's 12th) or withdrawn by a correction (488 replaces 484's 14th):
  `tools/edwards/clean.py` drops them. 1,783 paragraphs → 1,777 contracts →
  1,773 location lines placed with `corner.py` at `DPB_YEAR=1906` → 358
  resolved (319 by geometry, 2 retracted by `corner.py --retest`, 34 by name
  on three pages, 5 declined by name), 306 published on 197 pages (16 seeded),
  of which 79 add only the architect to a page that already dates the contract
  from the *Call*; 52 declined as repeats of the *Call*'s 1906 contract list
  (`loc-newspapers` batch `sn85066387-1906-building-contracts`) or a
  reprint; 22 held for a page. Most of the rest fit no parcel with a roll
  year of 1905–1909: the lot was rebuilt later. Placed by name: the Flood
  Building's restoration (Southern Pacific Co., eleven contracts, July –
  December), the Merchants' Exchange's rebuilding (D. H. Burnham & Co.,
  fifteen contracts not in the *Call*) and the French Savings Bank at 108
  Sutter (E. A. Bozio, eight). Left by name for a later run: the Chronicle
  Building (its page is a condominium with no single parcel), the Crocker
  Building's reconstruction (demolished), Hale Bros. on Market near Sixth,
  the Union Trust and Wells Fargo buildings, the Italian-American Bank, the
  Mutual Savings Bank and the Call (Spreckels) Building, none of which has a
  page under the number tried. Taken up: the *Call*'s held contract at 2665
  Lombard is the same filing and is declined there.
- **The 1907 issues, 2 May – 30 December (2026-12-12):** the same item, image
  leaves 978–1719 (issues of 2 May to 30 December 1907), batch `edwards-1907`,
  source ids `edwards-abstract-1907-n<page image>`. Ten readers on
  [`tools/edwards/BRIEF-1907.md`](../tools/edwards/BRIEF-1907.md), each issue
  dated from its masthead. **Image n is the OCR page index − 1** (n1141 in the
  OCR index is image n1140). The section sits in the first columns of the leaf
  after the front page and ends at ACCEPTANCES; four issues the OCR missed
  (leaves 1367, 1583, 1603 and a continuation on 1458) were found by readers
  checking gaps. The 27 December issue prints no contracts. 1,640 paragraphs →
  1,632 contracts (a reprint, a duplicate filing, a twice-printed paragraph,
  two cancellations and three printed corrections handled in
  `tools/edwards/clean.py`) → 287 resolved, 240 published on 152 pages (19
  seeded), 47 of them only adding the architect to a contract the *Call* or the
  *Daily Pacific Builder* already dated; 47 declined as repeats; 17 held. Most of
  the rest fit no parcel with a roll year of 1906–1910. Placed by name: the
  Metropolis Trust & Savings Bank at 625 Market (eleven subcontracts under
  Thompson-Starrett; Edwards names L. B. Dutton as architect where the page
  credits MacDonald & Applegarth, stated in its `unknowns`), the Palace Hotel's
  steel erection (W. B. Abbott Co.; its iron and elevator contracts are the
  *Call*'s $144,280 of 25 December) and the Pacific Building at 801 Market.
  Three placements were refused by hand: two parcels retired since corner.py's
  roll (181 Fremont, now a 2018 tower; 700 Kearny and 1900 Polk, redrawn) and
  "NE Sacramento & Leavenworth **137-6 therefrom**", a lot measured from the
  corner that the parser had read as the corner lot (`parse.py` now refuses
  "therefrom"). `parse.py` also reads South of Market's one-point corners ("N
  Mission & 2d NE 112 x NW 160"). The *Call* printed some 1907 contracts up to
  seven weeks after Edwards dated them: `repeats.py` now matches a cost within
  60 days. Left by name for a later run: a café's heating at
  "S Market & Annie" (the building not named), the Wilson Building at 147 Montgomery, the Builders'
  Exchange, sidewalk elevators at Fourth and Market for "Pacific Co."
- **The 1907 issues, 2 January – 1 May (2026-12-13):** the same item, image
  leaves 583–977 (issues 4713–4814), batch `edwards-1907a`, source ids
  `edwards-abstract-1907-n<page image>`. Eight readers on
  [`tools/edwards/BRIEF-1907.md`](../tools/edwards/BRIEF-1907.md); every issue
  dated from its masthead, the run of issue numbers and weekdays checked with no
  gap (no issue on 22 February). **The hOCR page index's offsets are
  characters, not bytes:** slicing the gzip's bytes drifted the hint files up
  to 19 leaves from the images by February, and a masthead check on four
  images caught it before any reader started. 1,254 paragraphs → 1,247
  contracts (seven reprints, repeats and printed corrections in
  `tools/edwards/clean.py`, one of them an owner correction: the Mercantile
  Trust Co's building on California) → 311 resolved; **241 declined as repeats**
  — this window is the *Daily Pacific Builder*'s 1907 reel and the *Call*'s
  list, which printed most of the same filings, so most of this batch's value
  is the architect and the trade contracts they left out — 70 published on 55
  pages (5 seeded), 26 of them only adding the architect; 17 held. Firsts here:
  Julia Morgan's two-storey frame building at 1050 Jackson (masonry, carpentry
  and plumbing, Arthur L. Crockett, 17 January 1907), the Haight Street
  apartments and stores at 1701 Haight (Chas. J. Rousseau), the Johann A.
  Schmidt Co. building at 101 Natoma (Herman Barth; an earlier contractor than
  the one the page had), 107 Stevenson (Will D. Shea, three trades), 2000 16th
  Street (E. W. Bennett & Co.'s factory). `corner.py --retest` disagreed on 7 of
  314; the four published ones (301 Columbus, 2 California, 701 Market and 24
  Ellis) were retracted before merge. A contract let months before it was
  filed ("Sept 26, 06" printed in January) sits on the page under the filing
  date, so `repeats.py` now measures the gap from the issue as well; a year
  misprint ("Jan 12, 06" in a January 1907 issue, "Nov 1, 07" in April) is
  dated by the issue (`clean.py`). Leaf 873's left column is lost in the
  binding: eight paragraphs are partial. Nothing left in the item.
- **1914 volume (2026-12-16):** item
  `mccords-edwards-abstract-from-records_1915-01-02_no-6829-no-7128` (the 1914
  issues, 1,169 page images, 299 issues), batch `edwards-1914`, source ids
  `edwards-abstract-1914-n<page image>`. 1,625 contracts and 2,323 permits
  read from the page images by fourteen readers (`BRIEF-1914.md`); 196 page
  entries, 214 held for a page, 396 rows left out because the page already
  has the contract or permit from the *Building and Industrial News* or
  another list. The whole volume's `_jp2.zip` (1.1 GB) downloads in six
  minutes and converts locally; the per-page `/page/nN.jpg` endpoint stalls
  after about 90 requests. The heading finder misses about one issue in ten
  (a lone "BUILDING CONTRACT" or "BUILDING PERMIT", a faint heading) and a
  list that reaches the foot of a column runs on at the top of the next:
  every reader was given the issues with no tile and the tiles ending at the
  page foot to check by eye, which added about 120 contracts and 90 permits.
  The permit lists are of $500 and over all year. The paper misprints the
  year ("Mar 12, 13" among March 1914 contracts): those are dated by the
  volume year only. Street-number rows (alterations) were taken only where
  the page's building is dated before 1914 by the assessor and the work is
  $2,000 or more: 19, among them Julia Morgan's addition to the Century Club
  at 1355 Franklin. One point placement on a parcel addressed on another
  street (Cortland for Santa Marina) was withheld. Tools: `prep-1914.py`,
  `publish-1914.py`, `hand-1914.py`, `force-num-1914.json`; readers' files in
  `out-1914/`. The 1915 issues are
  `mccords-edwards-abstract-from-records_1915-01-04_no-7427-no-7129`.
- **1915 volume (2026-12-17):** item
  `mccords-edwards-abstract-from-records_1915-01-04_no-7427-no-7129` (the 1915
  issues, 1,142 page images; the volume is bound in reverse, December first,
  and leaves 344 and 345 are not page images), batch `edwards-1915`, source ids
  `edwards-abstract-1915-n<page image>`. 1,201 contracts and 2,115 permits
  read from the page images by twelve readers (`BRIEF-1915.md`); 162 page
  entries on 162 pages, 185 held for a parcel with no page, 340 already on
  their pages from the newspapers and trade weeklies. Lessons: a printed
  correction can swap contractor and architect (image 644: the readers applied
  it); a contract refiled a fortnight later prints twice and is one contract;
  a guarantee bond and a vacuum-cleaner contract are filed among the building
  contracts and are not building work; two contracts 25 feet apart on one
  block face are two lots, and only the one whose distance matches the page
  is published. Run readers four at a time: a third wave of four used up the
  five-hour allowance. Tools: `mk_assign.py` (splits tiles among readers and
  writes their gap checks), `prep-1915.py`, `publish-1915.py`, `hand-1915.py`,
  `force-num-1915.json`; readers' files in `out-1915/`. The 1916 issues are
  the next item in the Internet Archive's list.
- **1915 supplement (2026-12-16, merged after `edwards-1915`):** batch
  `edwards-1915s`, the same source ids. A second session read the same 1915
  volume in parallel (eighteen readers, 1,201 contracts and 2,174 permits on
  299 filing days, 399 resolved) before either run had merged. Once
  `edwards-1915` (PR 987) was in, this reading was cut to the **79 pages that
  batch did not reach: 122 rows published there**, among them the Lewis
  Packing Co plant at 990 Columbus (D. D. Kearns) and Rudgear-Merle Co's
  1915 iron and bronze work in the Claus Spreckels building at 701 Market,
  placed by name since `corner.py --retest` put the lot 125 ft off. On the
  74 pages both runs reached, and wherever a page already dated the filing,
  the second reading was declined; its held and unplaced rows are not kept
  (`edwards-1915` records the same filings). **Its tools are committed** in
  [`tools/edwards/`](../tools/edwards/README.md) — `leaves.py`, `img.sh`,
  `BRIEF-1915.md`, `prep-1915.py`, `run-1915.sh`, `publish-1915.py`,
  `fixes-1915.json` — and are not the same scripts as the `/mnt` ones named
  above, which share two of the names. *Before starting a volume, check open
  PRs and the dossier for a run already on it.*
- **1916 volume (2026-12-18):** item
  `mccords-edwards-abstract-from-records_1917-01-02_no-5625-no-7429-no-7728` (the
  1916 issues, 1,192 page images in normal order; images 6 to 9 are a stray
  issue of January 1910, already read with its own volume), batch
  `edwards-1916`, source ids `edwards-abstract-1916-n<page image>`. 1,130
  contracts and 2,322 permits read from the page images by eleven readers
  (`BRIEF-1916.md`); 190 page entries on 190 pages, 171 held for a parcel
  with no page, 244 already on their pages. Lessons: the cutter misses a
  single "BUILDING CONTRACT" or "BUILDING PERMIT" and whole Saturday issues,
  so each reader confirms every issue front in its range against the page;
  a permit list can run in a shallow band across the tops of all four columns;
  the permits of a day with no list are printed in the next issue under their
  own dated sub-heading; a printed correction (image 943) can change only the
  owner; the printer sometimes drops "All work except" (image 256), so a
  whole-building price against a fixtures-only description is published as
  "work on" the building; a job whose corner is printed three ways (the Ford
  plant addition at Treat Avenue and 21st Street) is not published. Tools:
  `mk_sections.py` (issue fronts from the OCR text), `mk_assign.py`,
  `prep-1916.py`, `publish-1916.py`, `hand-1916.py`, `force-num-1916.json`;
  readers' files in `out-1916/`.
- **1917 volume (2026-12-18):** item
  `mccords-edwards-abstract-from-records_1918-01-02_no-7731-no-8030` (the 1917
  issues, 3 January – 31 December, 1,140 page images; jp2 leaf k is image
  n(k-1), the colour cards at leaves 0 and 1141), batch `edwards-1917`, source
  ids `edwards-abstract-1917-n<page image>`. 894 contracts and 1,492 permits
  read from the page images by twelve readers (`BRIEF-1917.md`; three
  printed corrections applied by hand, one duplicate dropped) → 2,381 rows,
  545 placed by `corner.py`, 102 published as 71 page entries on 71 pages,
  228 held for a parcel with no page, 107 declined as repeats of entries the
  pages already carry (105 from *Building and Engineering News*, which prints
  the same contracts and permits within a few weeks), 110 street-number
  alterations under $2,000 not published, 10 corners described by courses
  not placed. `corner.py --retest`: 178 of 179 ok; the one that disagreed
  (W Church 144 S Market, where Market crosses Church on the diagonal) was
  retracted before merge. Wartime: about two-thirds of 1916's volume, and
  many Saturday issues print one list or neither. Firsts here: the United
  States Envelope Co's building at 400 Second Street (Palmer & Petersen,
  W. H. Crim Jr., $123,638), the YWCA at 620 Sutter (permit, $150,000), the
  Falch & Knoll apartment building at 746 Geary with its fourteen trade
  contracts. **No issue of 17 August 1917 (No 7919) is in the scan**; the
  issue of 2 January 1917 is in the 1916 item. The permits are of $500 and
  over all year. A day's permits are sometimes printed in the next issue
  under their own dated sub-heading; a printed correction may change only a
  location (image 449, image 715). Readers called partnerships of two
  surnames private, and `vol.py merge` sets any owner without a firm or
  institution word to private. Notices of Acceptance are unread. The 1918
  issues are `mccords-edwards-abstract-from-records_1919-01-02_no-8037-no-8330`;
  its numbers start at 8037, so issues 8031–8036 (early January 1918) may be
  missing from the scans. Run it with the same tools: `EDW_YEAR`/`DPB_YEAR`
  and `EDW_VOL`/`DPB_VOL` set, a new brief only if the layout changed.
- **Verified:** 2026-12-18 (1917 volume: read 2,381 contracts and permits, 102 published as 71 entries on 71 pages, 228 held, 107 declined as repeats; `corner.py --retest` 178 of 179 ok, the one disagreement retracted; every leaf's lines checked to be in exactly one reader's file and inside its range; every owner named in a published entry checked to be a firm or an institution).
- **1917 supplement (2026-12-20, merged after `edwards-1917`):** batch
  `edwards-1917s`, the same source ids. The project thread that read 1915 and
  1916 read the 1917 volume too (eight readers, 893 contracts and 1,489
  permits, within one row of `edwards-1917`'s count) while PR 990 was still
  open, without knowing of it. Once `edwards-1917` was in, this reading was
  cut to the **65 pages that batch did not reach, one entry each**, among
  them the Sunset Branch Library's six contracts of 11 April 1917 (G. Albert
  Lansburgh, architect; P. J. Lynch, general contractor, $26,555), Miss
  Burke's School at 3065 Jackson (Julia Morgan; D. B. Farquharson, $40,308)
  and the Regents' store and loft building at 130 Sutter (Willis Polk & Co).
  Wherever a page already carried an `edwards-1917` entry or another contract
  entry of mid-1916 to 1918 the second reading was declined; its held and
  unplaced rows are not kept. Lesson: two sessions mine this source, so
  before downloading a volume check the open pull requests and the dossier
  on `main` for it. Its scripts are the `/mnt/project-files/edwards-abstract/`
  ones (`prep-1917.py`, `publish-1917.py`, `hand-1917.py`, `out-1917/`).
- **Verified:** 2026-12-20 (1917 supplement: 65 entries on 65 pages, each checked to carry no `edwards-1917` entry; every published row's street checked against its page's street, the six that differ being site-history parcels and a through lot; every owner named checked to be a firm or an institution).
- **Verified:** 2026-12-18 (1915 supplement: 122 rows published on 79 pages `edwards-1915` had not reached, each checked to carry no `edwards-1915` entry; `check.py --landed` clean; `corner.py --retest` on the full reading 368 of 370 ok, the one that disagreed kept by name as the Claus Spreckels building).
- **Verified:** 2026-12-18 (1916 volume: read 3,452 contracts and permits, 190 published on 190 pages, 171 held; every published row's street checked against its page's street, the eleven that differ being renamed streets (13th Avenue for Funston, Howard for South Van Ness), corner and through lots, and site-history parcels that now front another street; every owner named in the drafted text checked to be a firm or an institution; one doubtful reading checked against the image).
- **Verified:** 2026-12-17 (1915 volume: read 3,316 contracts and permits, 162 published on 162 pages, 185 held; every published row's street checked against its page's street, the eight that differ being renamed streets (13th Avenue for Funston, Howard for South Van Ness), site-history parcels that now front another street, a through lot from Minna to Mission, and the corner of Jones and Vallejo, now Russian Hill Place; every owner named in the drafted text checked to be a firm or an institution).
- **Verified:** 2026-12-16 (1914 volume: read 3,948 contracts and permits, 196 published on 196 pages, 214 held; every published row's street checked against its page's street, the five that differ being four site-history parcels and one withheld; two misprints the readers flagged checked against the image).
- **Verified:** 2026-12-14 (held take-up: 25 overdue held facts on parcels that now have pages. 11 were trade contracts an earlier run had already folded into the main entry on the page: declined, not held. 14 published as 8 entries: the six 1904 contracts for William Mooser and Edward G. Bolles's brick residence at NE Scott and California (2698 California, written as an earlier building since the roll dates today's 1971) in one entry citing its four page images, and Sylvain Schnaittacher's 1912 addition to 394 Pacific.)
- **Verified:** 2026-12-13 (2 January – 1 May 1907: read 1,247 contracts, resolved 311, published 70 on 55 pages, 241 declined as repeats; `corner.py --retest` 306 of 314 ok, one untested, the four published disagreements retracted before merge; eight readers checked mastheads and gaps across images 583–977).
- **Verified:** 2026-12-12 (2 May – 30 December 1907: read 1,632 contracts, resolved 287, published 240 on 152 pages; `corner.py --retest` 266 of 268 ok, one untested; the one that disagreed — SW Third and Market, 701 Market — retracted before merge).
- **Verified:** 2026-12-11 (5 June – 31 December 1906: read 1,777 contracts, resolved 358, published 306 on 197 pages; `corner.py --retest` 317 of 319 ok, the two that disagreed — 16th and Albion, Market and Third — retracted before merge; nine readers each checked the gaps between their leaves against the mastheads).
- **Verified:** 2026-12-07 (1905, 1904, 1900, 1908, 1909, 1910, 1911, 1912 and 1913 volumes: 30,783 read → 1,708 published, 1,962 held; plus 198 completions).
- **Verified:** 2026-12-22 (held take-up, six facts on pages seeded since: the three 1907-08 trade contracts for the Babcock Estate Company's class C building at NW California and Battery folded into one `site history` entry on 300 California, the record's lot W 121:9 by N 124 being the parcel's 15,097 sq ft exactly; the 1914 alterations at SW 3rd Avenue and Clement on 201 Clement; T. Paterson Ross's 1916 concrete building on 1721 15th Street; and the 1917 permit for J. Prout's apartment building on 1869 California.)
