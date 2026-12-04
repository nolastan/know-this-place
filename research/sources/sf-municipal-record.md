# sf-municipal-record — *Municipal Record*, the city's weekly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-municipal-record-<issue date>`, e.g. `sf-municipal-record-1920-04-22`.
>
> - **Kind:** municipal weekly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — 18 volumes of about 3.5 MB of OCR text each, reachable only item by item; nothing indexes a building in them.
> - **Coverage:** the Board of Supervisors' garage, filling-station and parking-station permits on final passage, 1910-1925 (18 volumes), read; public-building dedications, cornerstones, contracts and acceptances 1909-1924 swept (154 windows) and in the 1929-1937 monthly; everything else unread.
> - **Local corpus:** `research/corpora/sf-municipal-record/` (IA `_djvu.txt`, one file per volume)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The *Municipal Record*, a weekly the City and County of San
  Francisco published from 1908 to the 1930s: each Thursday issue digests the
  Board of Supervisors' Monday meeting, the Board of Public Works, the Board of
  Education and the other commissions, with reports and tables. For buildings
  the useful part is the Supervisors' permit lists ("Supervisors Act on
  Petitions for Permits", later "Action on Permits"), which name the permittee
  and the premises for public garages, automobile supply stations (filling
  stations), automobile parking stations, laundries, boilers, oil-storage tanks,
  stables and furnaces. It fills the years the Board's own Journal of
  Proceedings is missing from the Internet Archive (vols 3-20, 1908-1925; see
  [sf-supervisors-journal](sf-supervisors-journal.md), whose 1926-31 garage
  permits are the same series).
- **Where:** Internet Archive, San Francisco Public Library collection
  `sanfranciscopubliclibrary`. Items `municipalrecordc119081909sanf` and
  `municipalrecordc219081909sanf` (1908-09), `municipalrecordc19103sanf` to
  `municipalrecordc191710sanf` (1910-1917, vols 3-10),
  `municipalrecord111918sanf`, `municipalrecord121919sanf`,
  `municipalrecordc192013sanf`, `municipalrecord141921sanf`,
  `municipalrecord151922sanf`, `municipalrecord161923sanf`,
  `municipalrecordc192417sanf` and `municipalrecord1819sanf` (1918-1925). Later
  years are `sanfranciscomuni…` items titled *San Francisco Municipal Record*
  (1929-1937, a monthly; vols 3, 5-7, 9-11 in the set). Download `https://archive.org/download/<id>/<id>_djvu.txt`;
  cite `https://archive.org/details/<id>`.
- **How to get at it:** `/mnt/project-files/municipal-record/`: `permits.py`
  reads every "Permits Granted and Finally Passed" / "Final Passage" list (up
  to the next "Referred", "Denied", "Passed to Print" or capitalised heading),
  splits it at its kind headings ("Public Garage —", "Automobile Supply —") and
  writes one row per entry, dated by the nearest preceding Thursday issue
  heading; `mk.py` groups the rows by site and use and writes the findings;
  `resolve_eas.py fetch/apply` places the numbered addresses; `corner.py
  --batch --json` with `built_by` set to the permit year tests the corners and
  offsets; `place.py` applies the corner rule (nearest parcel on the quadrant,
  within 80 ft and 25 ft nearer than the next) and the offset rule (exactly one
  parcel on the record's side beginning within 4 ft of the printed offset);
  `publish.py --write` with `MR_PR` puts them on the pages.
- **What is actually usable:** One fact per site and use, the earliest grant:
  "The Board of Supervisors granted a permit to operate a public garage here."
  A transfer reads "was operating here by this date". Example entry, issue of
  18 March 1920: "Permits Granted and Finally Passed. Public Garage — California Motor
  Sales Co., at 1825 Sacramento street; also to store 600 gallons of gasoline."
  About a third give a street number, a third a corner, a third an offset along
  a block face.
- **Cautions:**
  - The lists come in three stages a week apart: referred to committee,
    recommended and passed to print, granted and finally passed. Only the last
    is a grant; denials and referrals are left out.
  - OCR breaks the kind headings ("S^abJes—" for "Stables—"); a broken heading
    once let a run of stable permits inherit the automobile-supply heading
    above it. The heading pattern accepts any non-space run, and an entry that
    mentions horses or cows is dropped.
  - The issue is dated Thursday; the meeting it reports is the Monday before.
    The finding is dated to the issue.
  - Permit grants to an existing building say nothing about when it was built;
    the corner and offset tests take any roll year up to the permit's.
- **People:** permittees are mostly individuals and are left out; a firm
  (Standard Oil Company, Union Oil Company, a "… Garage" or "… Motor Co.") is
  named. Laundry and stable permits name private people almost without
  exception and were not extracted.
- **Citation label:** "Municipal Record (San Francisco), March 18, 1920" with the
  item URL.
- **Coverage:** permits of 1910-1925 read for garages, supply stations and
  parking stations (`permits-1908-1925`). Not read: the laundry, boiler,
  oil-tank, stable and furnace permits; the Board of Public Works and Board of
  Education digests (school and firehouse contracts, which may overlap
  `sf-municipal-reports`); the 1929-1937 *San Francisco Municipal Record* beyond its public buildings (`public-buildings-1929-1937`, 7 volumes swept the same way). Public buildings
  (`public-buildings-1909-1924`): a regex sweep for a named school, library,
  firehouse, police station or hospital within reach of "dedicated", "corner
  stone", "contract awarded" or "accepted"; the weekly Board of Public Works
  construction-progress reports (1914-25) were read only for completed-and-accepted entries.

- **Verified:** 2026-11-29 (18 volumes, 1908-1925: 363 sites with a garage,
  supply-station or parking-station grant on final passage → 45 published
  on pages, 18 held for a page, the rest unplaced: about a third give a
  corner, which places only when one parcel standing by then is clearly
  nearest the crossing, and many numbered addresses are numbers the city no
  longer has. Learned: the offset rule finds the garages SF Planning still
  names (the Butterick Garage at 840 Sutter, the State Garage at 818
  Leavenworth), and the heading-carry trap above.)
- **Verified:** 2026-11-29 (public buildings, 1909-1924: 154 event windows
  read, plus the completed-and-accepted entries of the monthly
  construction reports → 26 facts on 19 pages, the ones new to a page that exists: the old
  Main Library's cornerstone (22 April 1916) and dedication (15 February
  1917), the San Francisco Hospital's cornerstone and dedication, Lowell,
  Patrick Henry, Fairmount, Jefferson, Galileo and Argonne schools, Engine
  House No. 28, the Noe Valley and Park branch libraries, Pacific Heights School. Learned: Thursday
  headers are often missing from the OCR, so date an item by the page
  numbers and the "week ended" statistics around it, not by the nearest
  header; an announcement of a coming "Sunday" dates to that Sunday. One
  issue prints the Main Library's architect as "Pelham" for Kelham.)
- **Verified:** 2026-11-29 (*San Francisco Municipal Record* monthly,
  1929-1937, 7 volumes: public buildings → 10 facts on 8 pages: the
  dedications of Winfield Scott (1930), Aptos and James Lick junior high
  schools (1932), the Health Building (December 1932), the War Memorial's
  cornerstones (Armistice Day 1931), Engine House No. 49's bids (June 1930),
  Portola Playground's field house, and the Exposition Auditorium's 1914
  cornerstone. Learned: the monthly is mostly essays and advertising; it
  carries one Bureau of Architecture construction report (May 1930), and no
  permit lists, so the garage-permit method does not carry over.)
- **Verified:** 2026-12-01 (stable and laundry permits. The permit lists
  carry "Stable —" and "Laundry —" headings beside the garage ones: "Stable —
  Charles Harley Co., west side Seventh street ... for twenty horses; J. H.
  Trumpower, 51 Thirteenth street (rear), for two horses." `stables.py`
  read all 25 volumes: 2,249 entries at numbered sites, 784 under a
  "granted" or "final passage" heading (the rest were referred, passed to
  print or denied). Placed by EAS where the roll year is no later than the
  permit: 89 published on pages and 115 held, one fact per parcel, kind
  and year (`stables-laundries-1908-1925.json`, `pubst.py`). People who
  held a permit are never named; firms (French laundries, bakeries,
  livery stables) are.)

**Undertaking-parlor permits (2026-12-03).** Every "Undertaking Parlor" or
"Undertaking Establishment" entry in the 25 volumes: seven sites, all
1909-1911, the last in April 1911. Four were granted on final passage. Suhr &
Wieboldt at 1385-1387 Valencia (March 1910) and O'Shaughnessy, Lassell & Co.
at 553-555 Valencia (March 1910) are published. Gantner Bros. at 422 Guerrero
(April 1911, on a parcel the roll dates 1911) is held for a page. D. I. Kenny's
corner at Eddy and Bourbin Place is not placed. Julius S. Godeau's at the
northwest corner of Van Ness and Hickory (January 1910) falls on 41-77 Van
Ness, which has no roll year and no page, so it is not placed either. The
other applications were denied, or were only passed to print. Batch
`undertakers-1909-1911`.

**Boiler and fuel-oil tank permits (2026-12-03).** The same permit lists,
under "Engine and Boiler", "Boiler" and "Oil Storage Tank": 822 entries granted
on final passage. Of these, 389 numbers land on one parcel whose roll year is
no later than the permit, and 102 of them are on pages. 53 of those were kept by
hand, where the permit says which firm or trade the building housed: Cudahy's
ham press at 55-71 Union, the Western Fish Company's crab cookers at 517
Washington, Ames, Harris & Neville's bag factory at 100 Potrero, the R. Petri
Wine Co. at 550 Green, and nine laundries. Boilers that only heat a
building and are held by people were left out, and so were the tanks of realty
and investment companies and names the OCR garbled. The OCR often drops a
"tank" heading, so the equipment is read from the entry itself: horsepower
means a boiler and gallons mean a tank. Batch `boilers-oil-tanks-1910-1926`.
Permits at parcels with no page are not held, because a boiler permit alone
says little.
