# sf-business — *San Francisco Business*, the Chamber of Commerce weekly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-business-<issue date>`, e.g. `sf-business-1927-01-12`.
>
> - **Kind:** business weekly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — 20 volumes of 2-4 MB of OCR each, reachable item by item.
> - **Coverage:** 1920-1932 swept for building sentences with a street address (20 volumes); the successor *Bay Region Business* 1944-1962 swept the same way (20 volumes); corners and unresolved numbers unread.
> - **Local corpus:** `research/corpora/sf-business/` (IA `_djvu.txt`, one file per volume)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** *San Francisco Business*, published weekly by the San Francisco
  Chamber of Commerce from 1920 (later twice monthly) into the 1930s. Its
  Industrial Department reported every week on "New Industries and
  Expansions" and removals: a firm's new factory, the building it leased or
  bought, the addition it was building, with the street address, floor area,
  storeys and often cost. Also feature stories on new headquarters (Spring
  Valley Water Company, 425 Mason) and building advertisements.
- **Where:** Internet Archive, SFPL collection: `sanfranciscobusi11920sanf`,
  `sanfranciscobusi3821sanf`, `sanfranciscobusi2121sanf`,
  `sanfranciscobusi41922sanf` … `sanfranciscobusi91924sanf`,
  `sanfranciscobusi1025sanf`, `sanfranciscobusi12126sanf`,
  `sanfranciscobusi1427sanf` … `sanfranciscobusi2233sanf` (20 items, 1920-1932;
  identifiers are irregular, list them from the collection). Successor *Bay
  Region Business*, `bayregionbusines…` (1944-1955), unread.
- **How to get at it:** `/mnt/project-files/sf-business/`: `sweep.py` takes
  every sentence with an SF street address or corner and building language,
  dated by the nearest preceding issue line ("San Francisco, January 6, 1922"
  to 1925; "SAN FRANCISCO BUSINESS, JANUARY 12, 1927" after); `target.py`
  picks the address the building claim is about (the one after "building",
  "plant", "factory" … and not after "from" or "formerly") and writes a
  findings skeleton for `resolve_eas.py`; `curate.py` holds the hand-written
  facts.
- **What is actually usable:** a firm moving into, leasing, buying or
  building at an address, often with the building's storeys, floor area and
  construction. A "new building" claim is checked against the roll year: it
  should agree within a year or two.
- **Cautions:**
  - Sentences usually carry two addresses, the old quarters and the new; only
    the new one gets the fact.
  - Advertisements run together in the OCR: an ad's "we have moved into our
    new building at …" can sit beside another firm's name (the Fireman's Fund
    ad beside an optical store's at 239 Grant was dropped).
  - The issue-date line is missing from some 1920-21 and 1925 issues; a date
    that fails to parse, or lands on the 39th, is checked by hand.
- **People:** firms are named; their presidents, managers and employees are
  left out.
- **Citation label:** "San Francisco Business, January 12, 1927" with the item URL.

- **Verified:** 2026-11-29 (20 volumes, 1920-1932: 343 building sentences,
  169 with a target street number, 82 resolved, 35 published on 35 pages:
  the Spring Valley Water Company's move into Willis Polk's 425 Mason, Western
  Union at 722 Market and its warehouse at 1045 Bryant, RCA's Pacific division
  in the Rosenstock Building, Carl Zeiss at 564 Market, the Hartford Building
  at 720 California, the S. S. White dental company at 450 Sutter, Samuel
  Altshuler's Willard battery building at 480 Second. Learned: the roll-year
  check makes "new building" claims safe to place.)
- **Verified:** 2026-11-29 (*Bay Region Business*, 1944-1962, 20 items
  `bayregionbusines…sanf` and `architectenginee5/61948-49sanf` in the same SFPL
  collection, no 1953 volume found: `sweep2.py` with the later header forms
  found only 35 building sentences, because the 1950s weekly is mostly
  Chamber news and its business column is short notes. 27 targets, 10
  published on 10 pages (Bethlehem Steel's 100 California, Western
  Machinery's 650 Fifth, U.S. Rubber's 6025 Third, Abercrombie & Fitch at 220
  Post, the National Automobile Club at 65 Battery, the Chamber's own 333
  Pine), 6 held for a page (Comstock Apartments at 1333 Jones, 1080 Chestnut's
  time capsule, Parke-Davis at 130 Ninth). Learned: a volume's OCR runs
  mastheads into the middle of an issue, so take the issue date from the
  masthead or running heads either side of the item, not the nearest
  preceding header; sweep dates were wrong for a third of items.)
