# sf-city-property-valuations — Valuation of Real Property Owned by the City and County of San Francisco (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-city-property-valuations-<edition year>`, e.g. `sf-city-property-valuations-1941`.
>
> - **Kind:** typed appraisal tables (scanned, Internet Archive) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high — typewritten tables whose OCR breaks every row apart; nothing indexes a building in them.
> - **Coverage:** every edition with a DATE BUILT column read except 1940: the 1941 block-order list (725 rows, 33 facts on 27 pages), the 1934 appraisement (530 rows, 2 facts on 2 pages) and the 1937 one (544 rows, 1 fact). The 1932-33 and 1943-68 editions print no date built.
> - **Local corpus:** `research/corpora/sf-city-property-valuations/` (page images, `<edition>/n<leaf>.jpg`)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The city Real Estate Department's yearly appraisal of every lot the
  City and County owned on 30 June, typed and bound, 1932 to 1968. Each row is
  one holding: **assessor block**, a description (the school, firehouse, police
  station, library, playground, reservoir or "Leased"), the department holding
  it, **DATE BUILT** (one line per building or wing, so a school with an
  auditorium of 1935 prints two years), a construction class (A–E), the land
  area in square feet and the estimated land and improvement values. Notes in
  parentheses carry dated events: "(Reconstr. 1934-35)" on the schools rebuilt
  for earthquake safety after the Field Act, "(Covered Passage 1941)",
  "(Slate blackboards 1941)", a former name.
- **Where:** Internet Archive, SFPL collection, items
  `valuationofrealp<year>sanf` for 1932, 1937, 1940, 1943, 1946, 1951, 1953,
  1955, 1957-63, 1965, 1967, 1968. Cite
  `https://archive.org/details/valuationofrealp<year>sanf/page/n<leaf>/mode/1up`.
  **The item `valuationofrealp1940sanf` holds two editions:** 1940, arranged by
  department (leaves 8-136), and 1941, one list in block order with a
  department column (leaves 140-256, table pages 7-59 on the even leaves 148-252;
  page 6, leaf 146, is the summary of totals). Odd leaves are blank versos.
  **The item `valuationofrealp1932sanf` holds three:** June 30, 1932 (leaves
  10-94) and 1933 (leaves 100-184), both by department with block and lots and
  **no date built**, and June 30, 1934 (leaves 202-294, by department, with
  DATE BUILT), cited as edition 1934. `valuationofrealp1937sanf` is 1937 alone
  (leaves 18-120).
- **Which editions date buildings:** only 1934, 1937, 1940 and 1941. The 1932
  and 1933 lists give block and lots; from 1943 on the column is gone (a few
  1953-55 rows carry "built 1895" in the description), and by 1968 the layout
  is name | department | area | values | block, with an occasional street
  number in the name. Checked 2026-12-28 by the headers of every edition's
  OCR and a page image of 1968.
- **How to get at it:** the OCR (`_djvu.txt`) is useless: digits are mangled
  (`I9O8`, `l423,22!|`) and the columns come out as separate runs, so a row
  cannot be put back together. Read the page images,
  `https://archive.org/download/<id>/page/n<leaf>_w1400.jpg`, which are clean
  typescript. Four parallel readers with one written spec
  (`research/tools/sf-city-property-valuations/SPEC.md`) read the 53 pages of
  the 1941 list in about four minutes each; two readers took the 1934 and the
  1937 edition, 50 pages each, in about four and a half minutes. Then
  `research/tools/sf-city-property-valuations/run.py`, edition by edition:
  `match` joins rows to pages on block and lot area, `findings` writes the
  findings file, `classify` tags each placed year against the page's dated
  entries (DUP / NEAR / NEW, plus later building entries), `decide` applies
  `decisions/<batch>.json` (the wording, declines and refusals made after
  reading each page), `publish` writes the pages. Add an edition to its
  `EDITIONS` table first.
- **What is actually usable:** one fact per year in DATE BUILT and per
  reconstruction note. Example row, page 8, block 92: "Hancock School /
  (Reconstr. 1934-35) / (Ad. Imp. Val. $11,480) | Education | 1911 1923 | B |
  29,475". The values and construction classes are kept in `extra`, not
  published.
- **Cautions:**
  - **Block plus land area is the address.** The list gives no street number.
    A page is the row's only where its parcel sits on the printed block and its
    roll lot area agrees with the printed land area within 3% (often to the
    square foot: Sherman School 75,625 against 75,624), and the page names the
    building or its use. With the area alone, require 0.6% and no other page
    on the block within 3%, and then read the page: two such matches (642
    Howard, 4700 3rd Street) were a store building and a commercial block, so
    the firehouse was elsewhere on the block.
  - **Most construction years are already on the pages.** The school
    department's annual reports, the *Municipal Record* and the 1969 firehouse
    survey have dated nearly every school and firehouse; 85 of 123 placed
    findings were within a year of a date the page already had. What this
    source adds is the second and third years (wings, auditoriums,
    gymnasiums), the 1934-35 reconstructions, and buildings since replaced.
  - **"Date built" is the city's year for the building standing in 1941.**
    Where the page shows the building was replaced (a 1957 firehouse, a 1999
    campus, a 1965 apartment block), the fact is framed as site history ("stood
    here in 1941"). Where the roll's year is the 1900 placeholder, the framing
    "here in 1941 had been put up" keeps it true either way.
  - Handwritten corrections occur (a struck year with another written in);
    treat them as doubtful and do not place on them alone.
  - Some names drift from the current ones: "Bay View", "LeConte", "Edwqrd
    Robeson Taylor" (typist's error).
- **People:** none beyond the names of schools and parks. Lessees are named
  where the city leased a lot; those seen were firms. Never carry a lessee who
  is a person.
- **Citation label:** "Valuation of Real Property Owned by the City and County
  of San Francisco, June 30, 1941 (Real Estate Department)", label "Real Estate
  Department, City and County of San Francisco, San Francisco Public Library
  (Internet Archive)".
- **Coverage:** `valuation-1941`: the 1941 block-order list, pages 7-59, every
  row (725). Not read: the 1940 edition in the same item (by department, the
  same buildings a year earlier), and the 16 other editions. The next batch
  worth taking was then said to be a late edition; it is not, since no
  edition after 1941 prints a date built.
  `valuation-1934` and `valuation-1937`: the two by-department editions,
  every row (530 and 544). Not read: the 1940 edition (by department, the
  1941 buildings a year earlier: expect nothing new), and the dateless 1932-33
  and 1943-68 editions, which could only say what the city held in a year.
  **What is left worth a run here is small:** a later edition's name and block
  could date a building's disappearance ("listed 1943, gone by 1946") for a
  building already placed — weak, and not attempted.
- **Verified:** 2026-12-28 (1934 and 1937: read 530 and 544 rows on 47 and
  52 pages; 184 and 202 dated → 232 and 268 findings; 92 and 107 placed; 3
  published on 3 pages — the Moulder Building, the Board of Education's
  offices of 1884 at 95 Gough, still listed in 1937; a Glen Park School wing
  of 1926, gone by 1937; the Sanchez School's year, 1927 — and the rest
  declined, nearly all as already on the page from the 1941 batch. Learned:
  each edition after the first mostly repeats the one already published, so
  the yield is in what differs between editions — a building listed in one
  and not the next. The 1941 refusals (642 Howard, 4700 3rd, 525 Brannan)
  recur in both editions with the same block and area, and were refused
  again.)
- **Verified (earlier):** 2026-12-24 (1941 list: read 725 rows on 53 pages, 204 with a
  date built → 292 findings (one per year, plus 26 reconstruction notes), 123
  placed on 76 pages, 33 published on 27 pages, 87 declined as already on the
  page, 172 not placed: 3 refused after reading the page, the rest with no
  page on the block or no page whose lot area and name agree. Conflicts stated
  on 3 pages (Engine 43 on Brazil Avenue, the Bay View police station, the
  first Glen Park School). Learned: the OCR cannot be used, the images can;
  block plus land area places a city lot as firmly as a street number does;
  read the page before trusting an area-only match.)
