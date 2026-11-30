# sf-context-statements — SF Planning historic context statements (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id `sf-context-statements`.
>
> - **Kind:** PDF reports (SF Planning) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** high — see the register for what that rates.
> - **Coverage:** 45 documents plus the 81-PDF DPR 523 survey-forms page read and
>   listed below; the rest are one open GitHub issue each. The biographies
>   collection is finished — all eight volumes read.
> - **Local corpus:** `research/corpora/sf-context-statements/`
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

## Where this source stands

This dossier is long because the source is 50 documents, each with its own
shape. Read the front matter, this board, and then only the section for the
document you are about to mine.

| | |
|---|---|
| **Read in full** | 47 documents — listed under "Read into the repo so far" below, each with its own notes section. **The count is the length of that list**, checked on 2026-09-02; 46 with the SoMa survey table on 2026-10-21. 47 with the survey's five district records on 2026-10-25. The biographies collection is **one entry for eight PDFs**, so finishing it — volumes S–U and V–Z on 2026-09-02 — did not change it. If you add a document, add it to the list and count the list. |
| **Findings files** | One per document, under `findings/sf-context-statements/`. **Their counts are in [findings/INDEX.md](../findings/INDEX.md)**, which is generated from the files and cannot go stale; this cell used to list them by hand, ran to 6 KB, and said of itself that it was behind (removed 2026-10-21). |
| **Remaining** | **No adopted statement is left unacquired.** #115 asked for the Market & Octavia Historic Resources Survey (the per-property record the 2007 context statement doesn't carry); this line said "still to acquire" long after `market-octavia-survey-forms` answered it on 2026-09-03 — a stale note that cost a 2026-09-22 session a full read-and-resolve pass on the already-published `market-octavia-hcs` context statement before the duplication was caught. The three **district-level** DPR 523 records the survey-forms pass read but did not extract are now also read (`market-octavia-district-records`, above) — 429 of their 434 rows are contributor-status *designations*, not construction facts, and were published to `historic_survey` panels rather than the timeline, since `check.py --overlap` found the appendix year-built rows in the sibling `market-octavia-hcs`/`-survey-forms` batches restate what the page already shows from the assessor roll. The dated alterations in the 111 forms that carry a construction history are read too (`survey-forms-alterations`, 2026-10-27). What is genuinely left: the Hayes Valley district's original 372 contributors, identified by a 1997 Caltrans survey and never individually listed anywhere this module has found; and, from the South of Market survey's district records (read 2026-10-25 as `soma-district-records`; there are five, not the six this line used to say), the pre-1906 South Park residents table, whose houses all burned, which could go on the South Park place page and nowhere else. The survey's per-property results table, which the statement cites as "attached", is read (`soma-survey`, 2026-10-21); its individual DPR 523A/B forms sit behind the survey's interactive map and are not fetched. Search open issues for `sf-context-statements`. |
| **Batch unit** | one statement = one run. Most are 60–260 pages and go end to end in a session; take a second one if the first finishes early. |
| **Reading order** | the earlier statements each taught something the next one needed. The two under "Traps that apply to every statement" below are the ones nobody should re-learn. |

## Traps that apply to every statement

- **The inventory is often not in the statement.** Central SoMa, Central
  Waterfront, Corbett Heights, Duboce Triangle, Eureka Valley, Inner Sunset,
  OMI and Mission Dolores all have no appendix inventory table; the addresses
  are in adoption packets, reprinted earlier surveys, builder tables, figure
  captions or the narrative. Check what shape the document is *before* planning
  the read.
- **The addresses in a table are the survey's, not the city's.** Follow the
  APN, check both against EAS, and expect retired APNs.
- **A point-placed address is on the block's number line, not in the parcel's
  range field.** Where EAS carries no parcel for an address the resolver places
  it by point, and the point can land in the neighbour. Reading all 61 such
  resolutions the range test raised (issue #222) found the signal that
  separated right from wrong every time: **another parcel holding a number
  between the address and the parcel the point chose.** With nothing in
  between, all 35 were correct; with something in between, all 13 were the
  neighbour or several doors past it — 782 Sacramento on 766–768 with 770 and
  776 in between, 250 Columbus on 270 with 256 in between, 60 Spofford past the
  end of a street that runs to 54. Six of the thirteen were past their block
  face entirely. `resolve_eas.py report` now prints that line under each raised
  resolution. It is blind where a block carries no parcel joins in EAS at all,
  and says so; 265 Union Street got through it that way and the assessor's own
  `property_location` — 287–289 Union — is what caught it.
- **A statement contradicts itself often enough to plan for it.** State the
  disagreement in the page's `unknowns`; never adjudicate.
- **A printed landmark number is a claim to check, not an identification.**
  A 2026-09-18 audit compared every resolved finding naming one City Landmark
  number (176) with the parcel DataSF `97yj-54sx` gives that number. 19
  disagreed. Twelve were stale or split parcels: `3tsw-4idn` carried the
  Article 10 landmark on the finding's parcel too, or the list's APN was
  retired. Two were the wrong number. The biographies D–F volume calls St.
  Ignatius Church #172, which is St. Boniface, and St. Ignatius is on no list.
  The Progressive Era statement calls Our Lady of Guadalupe No. 244, which is
  the Dressler Building; the church is No. 204. Four were the wrong parcel,
  with the right number: Calvary Presbyterian at "2501 Jackson" (EAS: Alta
  Plaza Park); the Sentinel Building at "935–951 Kearny" (the Saint Paul Hotel
  across the street); the McMullen House at "327 Guerrero", printed that way by
  two statements, for 827; and the Lilienthal-Pratt House at "1820 California",
  a separate parcel from the 1818 house. The Crown Zellerbach Building was the
  nineteenth (PR #380). *Check the number against `97yj-54sx`. Check the
  parcel against `3tsw-4idn`'s `name` and its `Article 10 Individual Landmark`
  token. A number that matches both identifies the building. A number that
  matches neither is the source's error, so record it in `unknowns`.*
- **Condominium parcels take out a large slice of any Mission-area
  inventory** — 31 of the Market & Octavia addresses and 5 of the 18
  individually eligible Mission Dolores properties.
- **Drafts and finals coexist and the final can still say DRAFT.** Take the
  file the adopting body listed.
- **Two statements can cover the same buildings.** The Transit Center survey
  area (2008) sits inside the Central SoMa survey area (2016), and 57 of the
  123 pages the Transit Center pass reached already carried the Central SoMa
  panel and, on several, the same facts. Before publishing a district
  statement, check which of its parcels this repo has already documented from a
  neighbouring survey — the overlap decides what each fact adds. **The renderer
  now holds a list of `historic_survey` panels**, one per survey, so the second
  survey to reach a building no longer has to overwrite the first or be written
  into its panel under its name; both of those lose a fact. A page with one
  survey keeps the plain object.
- **A thematic statement with no inventory can still be the densest kind.**
  The Sunset builders statement has no appendix table, no APNs and no survey
  results, and yielded 158 address-level facts from 121 pages — because its
  subject is the builders, so nearly every address it prints carries a builder,
  a build year or both. Its seams are the photograph captions that illustrate
  the building typologies and the architectural styles, the builder biographies
  (offices, sales offices, the builders' own houses), and above all the
  model-home lists, which give a name, an address and a month each. Read the
  captions and the lists before judging a themed statement thin.
- **A page can already carry another statement's survey panel.** Check
  `historic_survey.source` before writing: append your own panel to the list,
  never overwrite theirs and never add your rows to it — a row inside a panel is
  a claim of that panel's survey, so writing yours there misattributes it. 320 Judah
  Street was carrying the Duboce Triangle statement's panel when this run
  arrived. Where a page is already taken, the contribution goes to the spec
  rows and the timeline instead.
- **A row of buildings is not a range.** Statements print "3253 through 3259
  Baker Street" and "the bungalows at 14-62 Avila Street" for a row of separate
  houses, and the resolver's range machinery — built for one building with a
  two-number address — expands the pair and then declines, because the numbers
  are on different parcels. Record only the two numbers the source actually
  prints, one finding each. The buildings between them are real, but their
  numbers are an inference: the PPIE statement calls 215-287 Avila Street
  *twelve* bungalows and 2122-2146 Bay Street *five*, spacings no enumeration
  would have guessed.
- **A roll build year of 1900 is a floor, not a date.** Civic and institutional
  parcels come off the assessor's roll as built 1900 — Moscone Park, Marina
  Middle School and Claire Lilienthal School all do — and the PPIE statement
  says outright that 1900 on the roll may stand for something earlier. Never
  publish it as a source-versus-assessor disagreement about a year.
- **A survey's own year column may be the assessor's, and then it is not
  evidence.** The 1990 UMB survey's appendix table heads its YEAR column with
  "the year of construction according to the Assessor's Records. It is not
  necessarily accurate" — so a `completed_conflict` built from it would state a
  disagreement between the assessor and the assessor. The same document's
  inventory forms research the date independently, from city directories, the
  *Daily Pacific Builder* and permit notices, and those *are* evidence. **Read
  the key before treating a column as the source's own claim.**

- **A style guide with no inventory table is dense and cheap, and its dates
  are half borrowed.** The Victorian Era Styles statement runs 45 pages, has no
  appendix, no APN and no survey results, and still yields 45 numbered-address
  mentions — because it is illustrated, and every figure caption gives an
  address, a style, a landmark number and a year. But only the landmarks'
  years are researched; the rest are the assessor's roll figure, printed
  without a word to say so. See [../LESSONS.md](../LESSONS.md).

- **A styles statement's date is the date of the work it describes, not the
  parcel's construction year.** 74 of the 182 facts published from the Modern &
  Postmodern statement disagree with the assessor's roll year, and 40 of those
  by more than three years — because the statement is dating an addition, a
  conversion or a later building on a parcel the roll still dates by its oldest
  structure (Levi's Plaza 1981 against a roll year of 1907; the SFAI addition
  1966-70 against 1926; One Montgomery's 1982 roof terrace against the 1908
  bank). Only the small gaps are a disagreement about one building and one
  event. **Write `completed_conflict` on the small gaps and leave the large ones
  alone**, or the page will state a contradiction that isn't there.

- **The site does not use every analysis neighborhood.** `--area-from-nhood`
  files a parcel under the analysis neighborhood the assessor gives it, and two
  of those are not directories: the site splits "Financial District/South Beach"
  into `financial-district`, `south-beach`, `south-of-market`, `east-cut`,
  `union-square` and `chinatown` by street, and files "Twin Peaks" parcels under
  `castro`. `check.py` catches it — the fix is to take the directory the site
  already uses for that street, read off its existing pages, and say so in
  `resolution.method`.

- **A citywide statement lands on superblocks, and a superblock takes more than
  one building.** Yerba Buena Gardens is one parcel of 454,537 square feet
  carrying both the Moscone Convention Center and the Children's Creativity
  Museum; the survey panel there can hold neither a single year nor a single
  architect without misattributing one of them. Same shape at 1 Kearny Street,
  which is also 700 Market Street today.

- **A scanned appendix with no text layer can be the whole yield.** The 2004
  sexual-identity subcultures statement returns 841 lines of text from
  `pdftotext` and none of them are its two densest pages: Appendix C and
  Appendix D are images, and between them they carry 160 of the document's 188
  findings. `pdfimages -list` tells you a page is an image; `pdftoppm -r 400
  -png -x <x> -y <y> -W <w> -H <h>` crops a column of it at a time so it can be
  read. **Check every page for a text layer before believing a thin
  extraction.**
- **`(extant)` / `(demolished)` in the source is worth more than an inventory
  table.** The counterculture statement marks nearly every address it prints,
  and a demolished building is `rejected`, never `resolved` — the street number
  usually still resolves, and publishing against it hangs a 1967 fact on
  whatever replaced the building. Where a statement does not mark them, look for
  the phrase in its narrative before resolving.
- **A "strategy" on the completed list is not a context statement.** The LGBTQ+
  Cultural Heritage Strategy is 56 pages of recommendations and yields exactly
  nothing. Read the table of contents first: chapters named for goals and
  actions mean a policy document; chapters named for property types, periods or
  a study area mean a resource document.
- **The vault serves an HTML shell.** `SharedLinks.aspx` is not the PDF; the
  REST content URL is built from the page's own `accesskey`. Worked examples
  throughout the per-document notes below.


- **What:** The historic context statements SF Planning has adopted for
  individual neighborhoods and survey areas — consultant reports that set out
  an area's development history and then inventory its buildings. They are the
  richest address-level history available for the districts that have one, and
  they name streets and numbers constantly. The landing page listing the
  adopted statements is
  `https://sfplanning.org/project/sf-histories-historic-context-statements#completed`.
- **Read into the repo so far:**
  - Damon Scott for the Friends of 1800, *Sexing the City: The Development of
    Sexual Identity Based Subcultures in San Francisco, 1933–1979*, historic
    context statement, adopted 2004 (23 pp.), source id
    `sexual-identity-context-statement`. Issue #64, PR #209. Not in the M-Files vault: a
    plain PDF at
    `https://sfplanning.s3.amazonaws.com/archives/documents/6691-Sexual%20Identity%201933-1979.pdf`,
    which is both the fetch URL and the citation. Its own title page and PDF
    metadata say "Final Draft"; SF Planning's completed list calls it adopted
    2004, and that is what the citation says. See "The sexual-identity
    subcultures statement" below.
  - Donna Graves for San Francisco Heritage, *Citywide Historic Context
    Statement for Counterculture (1965–1975)*, Context: Cultural, adopted
    17 July 2024 (133 pp.), source id `counterculture-context-statement`. Issue
    #68, PR #209. Same M-Files vault, but served by the `link.ashx` download form rather
    than a REST content path, and the download is 64 MB — `curl -o` to a file,
    not through a pipe. See "The counterculture statement" below.
  - San Francisco Planning Department, *LGBTQ+ Cultural Heritage Strategy*,
    August 2020 (56 pp.), source id — none; **nothing in it is citable at
    address level.** Issue #65, PR #209. Same M-Files vault, REST content path built
    from the `accesskey` on
    `https://sfplanning.org/project/lgbtq-cultural-heritage-strategy` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/c931015757ae47d251d562fee88c5dfa619620530829b1eb9e140440b375ac87/content`.
    See "The LGBTQ+ Cultural Heritage Strategy" below.
  - Mary Brown, San Francisco Planning Department, *San Francisco Modern
    Architecture and Landscape Design 1935-1970 Historic Context Statement*,
    adopted 12 January 2011 (330 pp.), source id
    `modern-architecture-context-statement`. Issue #81. Not in the M-Files
    vault: a plain PDF at
    `http://sfplanninggis.org/docs/Historical_Context_Statements/Modern%20Architecture%20Context%20adopted%20Jan%202011.pdf`,
    which is both the fetch URL and the citation. The densest single document
    in the register. See "The Modern Architecture and Landscape Design
    statement" below.
  - Page & Turnbull for the San Francisco Planning Department, *San Francisco
    Filipino Heritage: Addendum to the South of Market Historic Context
    Statement*, final report, 13 March 2013 (98 pp.), source id
    `soma-filipino-heritage-addendum`. Issue #67. Not in the M-Files vault: a
    plain PDF at
    `https://default.sfplanning.org/Preservation/central_soma_hrs/SOMA_Filipino_Heritage_HCS_Final_Report-031313.pdf`,
    which is both the fetch URL and the citation. See "The SoMa Filipino
    heritage addendum" below.
  - ICF for the San Francisco Planning Department, *Theme Study: Early
    Residential Development in San Francisco, 1848–1899*, Context: Residential
    (1848-1989), Subcontext: Single-Family, submitted 10 June 2021, adopted
    3 September 2025 (75 pp.), source id `early-residential-theme-study`.
    Issue #79. Same M-Files vault, REST content path built from the page's own
    `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/647bf691ec66d716eeec9729114a47062fc8e1147efa8ea10f88037f2e3e883b/content`.
    The thematic companion to the Early Settlement Era Styles statement and
    overlapping it heavily. See "The Early Residential Development theme study"
    below.
  - Hannah Lise Simonson, Page & Turnbull, for the San Francisco Planning
    Department, *San Francisco Modern & Postmodern Architectural Styles
    (1960-2000) Historic Context Statement*, Context: Architectural Methods &
    Styles, part of the SF Survey Cultural Resources Survey, adopted 21 August
    2024 (189 pp.), source id `modern-postmodern-styles-context-statement`. Same
    M-Files vault, REST content path built from the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/12bf7fd7aa07e2b779e0afc717eb0d789b9ba378bf6e80f7f8a1ce30cdc8946f/content`.
    The fifth and largest of the styles series, and an addendum to the *Modern
    Architecture and Landscape Design, 1935-1970* statement, which is issue #81.
    See "The Modern & Postmodern Architectural Styles statement" below.
  - Branden Gunn and Alex Westhoff, San Francisco Planning Department, *Early
    Settlement Era Styles (1848-1906) Historic Context Statement*, Context:
    Architectural Methods & Styles, part of the SF Survey Cultural Resources
    Survey, dated 19 March 2025 (42 pp.), source id
    `early-settlement-era-styles-context-statement`. Same M-Files vault, REST
    content path built from the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/76d410415bb783f87a77ec44eeeafee1a658bc4e68e2cab5fe5abf1273e1ad25/content`.
    The third of the styles series, after Victorian and Progressive Era. See
    "The Early Settlement Era Styles statement" below.
  - Elena Moore, San Francisco Planning Department, *Modernistic Styles
    (1925-1965) Historic Context Statement*, Context: Architectural Styles, part
    of the SF Survey Cultural Resources Survey, adopted 15 February 2023 (36
    pp.), source id `modernistic-styles-context-statement`. Same M-Files vault,
    REST content path built from the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/290f585014ec4299f515a535a562343079f408e9d548f966f723afb32101fff9/content`.
    An addendum to the *Modern Architecture and Landscape Design, 1935-1970*
    statement, which is issue #81. See "The Modernistic Styles statement" below.
  - Elena Moore, San Francisco Planning Department, *Progressive Era & Early
    Revival Styles (1890-1930) Historic Context Statement*, part of the SF
    Survey Cultural Resources Survey, adopted 18 January 2023 (82 pp.), source
    id `progressive-era-styles-context-statement`. Same M-Files vault, REST
    content path built from the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/5c9487ef3fe2e54195baf95878f34c32e7a6e474ca0ff21bcf17fe715c68260a/content`.
    The sibling of the Victorian Era Styles statement and by the same team. See
    "The Progressive Era & Early Revival Styles statement" below.
  - Anne Greening and Elena Moore, San Francisco Planning Department,
    *Victorian Era Styles (1870-1910) Historic Context Statement*, part of the
    SF Survey Cultural Resources Survey, adopted 2022 (45 pp.), source id
    `victorian-era-styles-context-statement`. Listed on the SF Planning page as
    "Victorian Era Styles (1870-1910) (Adopted 2022)". Served from the same
    M-Files vault, REST content path built from the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/a4419d21510fea07d658880f76f2fd18d7316a7921cf41c4baca421190542a30/content`.
    The vault's PDF was last modified 29 August 2023, a year after adoption; it
    is the file the listing points at. See "The Victorian Era Styles statement"
    below.
  - San Francisco Landmarks Preservation Advisory Board (Vincent Marsh, project
    manager), *A Context Statement and Architectural/Historical Survey of
    Unreinforced Masonry Building (U.M.B.) Construction in San Francisco from
    1850 to 1940*, San Francisco Department of City Planning, November 1990
    (724 pp.), source id `umb-survey-1990`. Listed on the SF Planning page as
    "A Context Statement and Survey of Unreinforced Masonry Buildings (UMB)
    1850-1940 (Adopted 1991)". Served from the same M-Files vault as Dogpatch
    and the rest, and the REST content hash is once more the page's own
    `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/de4ab5d53839bb7c49ab1a2e10876d4a39e7dbacc6eccc90508e51012b8f4456/content`.
    The vault's copy **is the Internet Archive's scan** (its PDF metadata says
    so), and the same item is open at
    `https://archive.org/details/contextstatement00sanf` in the
    `sanfranciscopubliclibrary` collection — the collection the leads table
    already points at. See "The unreinforced masonry survey" below.
  - Kelley & VerPlanck Historical Resources Consulting, *Bayview-Hunters Point
    Area B Survey: Town Center Activity Node — Historic Context Statement*,
    prepared for the San Francisco Redevelopment Agency, adopted February 11,
    2010 (197 pp.), source id `bvhp-area-b-context-statement`.
  - San Francisco Planning Department (Jonathan Lammers, project manager),
    *Central SoMa Historic Context Statement & Historic Resource Survey*,
    adopted by the Historic Preservation Commission March 16, 2016, Motion No.
    0277, Case No. 2011.1356E (115 pp.), source id
    `central-soma-context-statement`. The survey adopted with it — the
    property information catalog and the survey results table, which are in
    the hearing packet rather than the statement — is cited separately as
    `central-soma-survey`
    (`https://sfplanning.s3.amazonaws.com/commissions/hpcpackets/Central%20SoMa.pdf`,
    548 pp.). See "The Central SoMa statement" below.
  - San Francisco Planning Department, *Central Waterfront Cultural Resources
    Survey: Summary Report and Draft Context Statement*, prepared with the
    Central Waterfront Survey Advisory Committee, San Francisco Architectural
    Heritage, the Dogpatch Neighborhood Association and Page & Turnbull,
    Architects, October 2000 – October 2001, adopted 2001 (43 pp.), source id
    `central-waterfront-context-statement`. Listed on the SF Planning page as
    "Central Waterfront Survey and Context Statement (Adopted 2001)". See
    "The Central Waterfront statement" below.
  - Michael R. Corbett, *Corbett Heights, San Francisco (Western Part of
    Eureka Valley) Historic Context Statement*, prepared for Corbett Heights
    Neighbors and funded by the Historic Preservation Fund Committee, adopted
    by the Historic Preservation Commission 16 August 2017, Motion No. 0314,
    Case No. 2015-006003SRV (261 pp.), source id
    `corbett-heights-context-statement`. The PDF is served from
    `default.sfplanning.org`, not the S3 archive:
    `http://default.sfplanning.org/Preservation/CorbettHeightsHCS/hp_corbett_hcs_HCS_FINAL-081617.pdf`
    (there is a May 2017 draft alongside it — take the FINAL). See "The
    Corbett Heights statement" below.
  - Christopher VerPlanck, *Dogpatch Historic District Survey* (description of
    the neighborhood, context statement, illustrations and survey forms),
    September 2001, adopted 2001 (35 pp.), source id
    `dogpatch-context-statement`. Listed on the SF Planning page as "Dogpatch
    Historic Context Statement (Adopted 2001)". It is **not** on the S3
    archive; SF Planning serves it from an M-Files vault, and the
    `SharedLinks.aspx` URL returns an HTML shell, not the PDF. The file itself
    is at the REST path that page's script names —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/3e8b29b9c2a36962ffa191a884c1aabb534f7de60b3808d9f8d7bfd966aa6d57/content`
    — while the `SharedLinks.aspx` form is what a page cites. See "The Dogpatch
    survey" below.
  - Christopher VerPlanck (VerPlanck Historic Preservation Consulting), *Duboce
    Triangle Historic Context Statement*, prepared for the Duboce Triangle
    Neighborhood Association, dated August 26, 2022, adopted 2022 (181 pp.),
    source id `duboce-triangle-context-statement`. The PDF is on the S3 archive
    at
    `https://sfplanning.s3.amazonaws.com/default/files/Preservation/DuboceTriangleHCS/preserv_duboce_triangleHCS-draft.pdf`.
    The cover and every page header read **DRAFT**, and the SF Planning listing
    page carries it under "Duboce Triangle Historic Context Statement (Adopted
    2022)"; there is no non-draft file. Cite it as adopted 2022 and say the file
    is the draft. See "The Duboce Triangle statement" below.
  - Elaine B. Stiles, *Eureka Valley Historic Context Statement*, prepared for
    the Eureka Valley Neighborhood Association with the San Francisco Historic
    Preservation Fund Committee and the Planning Department, adopted by the
    Historic Preservation Commission December 20, 2017 (260 pp.), source id
    `eureka-valley-context-statement`. The PDF is served from
    `default.sfplanning.org`, not the S3 archive:
    `http://default.sfplanning.org/Preservation/EurekaValleyHCS/hp_eureka_valley_hcs_HCS_FINAL-122017.pdf`
    (there is an April 2017 review draft alongside it — take the FINAL). **The
    cover of the FINAL carries the adoption line, but every page header still
    reads "DRAFT ‐ Eureka Valley Historic Context Statement / May 2017."** Cite
    it as adopted 2017. See "The Eureka Valley statement" below.
  - Carey & Co., Inc., *Historic Resources Evaluation: Glen Park Community
    Plan*, prepared for PBS&J, dated December 21, 2010, adopted 2011 (118 pp.),
    source id `glen-park-context-statement`. **It is not titled a context
    statement** — it is the CEQA historic resources evaluation for the Glen
    Park Community Plan EIR, containing a context statement as one of its four
    tasks — and SF Planning lists it as "Glen Park Historic Context Statement
    (Adopted 2011)". SF Planning serves it from the same M-Files vault as the
    Dogpatch survey, so the `SharedLinks.aspx` URL returns an HTML shell; the
    file itself is at the REST path
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/e21915779d1b8ac21bb5023f7b6d453afaec3018897014eb32cd699ef9af3fc3/content`
    while the `SharedLinks.aspx` form is what a page cites. See "The Glen Park
    evaluation" below.
  - Kelley & VerPlanck Historical Resources Consulting (Tim Kelley and
    Christopher VerPlanck), *India Basin Survey, San Francisco, California —
    Final Report*, prepared for the Bayview Historical Society, dated May 1,
    2008, adopted 2008 (120 pp.), source id `india-basin-context-statement`.
    Listed on the SF Planning page as "India Basin Survey and Context Statement
    (Adopted 2008)". It is on the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/4049-Final_India%20Basin_05.01.08.pdf`.
    Same consultants as the Bayview-Hunters Point Area B statement two years
    later, and the two overlap on the three India Basin buildings that already
    had pages here. See "The India Basin survey" below.
  - Kelley & VerPlanck Historical Resources Consulting, *Transit Center District
    Survey, San Francisco, California — Final*, prepared for the San Francisco
    Planning Department, dated July 22, 2008 (95 pp.), source id
    `transit-center-district-survey`. SF Planning lists it as "Transit Center
    District Survey (includes HCS) (Adopted 2012)"; the file itself is the July
    2008 final, so cite it as adopted 2012 and say the report is dated 2008. It
    is on the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/4039-Final%20Transit%20Center.pdf`.
    The 74-page context statement is followed by a DPR 523 D district record for
    the proposed New Montgomery, Mission & Second Historic District and three
    appendix tables. **Its survey area sits inside the Central SoMa survey area**,
    which this repo read in 2026-08-12 — expect half its parcels to have pages
    already. See "The Transit Center District survey" below.
  - San Francisco Planning Department, *Inner Mission North 1853-1943 Context
    Statement* (62 pp., dated on its own title page "October 2001 – September
    2005"; SF Planning's listing page files it as adopted 2004), source id
    `inner-mission-north-context-statement`. Prepared under a series of
    Certified Local Government grants documenting the northern Mission in
    three successive survey areas (2001–02, 2003–04, 2005–06). Served from the
    same M-Files vault as the Dogpatch survey and the Glen Park evaluation, so
    the `SharedLinks.aspx` URL again returns an HTML shell; unlike those two,
    the REST content URL's hash *is* the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/ef5726f8f01317048294fa4befc3151c63c7d0f43ec4a26cbf5c21877a313274/content`
    — confirmed from the `SharedLinks.aspx` page's own markup rather than
    assumed. See "The Inner Mission North statement" below.
  - San Francisco Planning Department (Mary Brown, Preservation Planner),
    *Sunset District Residential Builders, 1925–1950 Historic Context
    Statement*, dated April 3, 2013, adopted 2013 (121 pp.), source id
    `sunset-builders-context-statement`. Developed to frame the 2012 Sunset
    District Historic and Cultural Resource Survey of about 2,800 buildings,
    and funded in part by the California Office of Historic Preservation. The
    PDF is on `default.sfplanning.org`, not the S3 archive and not the M-Files
    vault:
    `https://default.sfplanning.org/Preservation/sunset_survey/Adopted_SunsetHCS.pdf`
    — a plain fetch, and `pdftotext -layout` reads it cleanly. See "The Sunset
    builders statement" below.
  - William Kostura, *The Inner Sunset: A Historic Context Statement*,
    prepared for the San Francisco Office of Economic and Workforce
    Development, the Historic Preservation Fund Committee, and Inner Sunset
    Park Neighbors, adopted 2024 (238 pp.), source id
    `inner-sunset-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park and Inner Mission North, so the `SharedLinks.aspx`
    URL again returns an HTML shell; the REST content hash is once more the
    page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/9971e8675ef958ced768dcf473ae90d4f57de4db30ba58a6056473462e5f67da/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. See "The Inner
    Sunset statement" below.
  - Richard Brandi and Woody LaBounty (Western Neighborhoods Project), *San
    Francisco's Ocean View, Merced Heights, and Ingleside (OMI) Neighborhoods,
    1862-1959: A Historical Context Statement*, prepared for the San Francisco
    Historic Preservation Fund Committee, adopted January 2010 (64 pp.),
    source id `omi-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park, Inner Mission North and Inner Sunset, so the
    `SharedLinks.aspx` URL again returns an HTML shell; the REST content hash
    is once more the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/2d0ca8733f531763d1037c5664cf0854ee05d0a478351f4393e05b76d660539c/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. See "The OMI
    statement" below.
  - Page & Turnbull, Inc., *Historic Context Statement: Market and Octavia
    Neighborhood Plan Area, San Francisco, California*, endorsed by the
    Landmarks Preservation Advisory Board 19 December 2007 (136 pp.), source id
    `market-octavia-context-statement`. On the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/4688-M%26O_Context-LPAB121907.pdf`.
    Every page footer reads "Draft Endorsed by Landmarks Preservation Advisory
    Board on December 19, 2007"; the SF Planning listing page carries it as
    "Market Octavia Plan Area Historic Context Statement (Adopted 2007)" and
    there is no non-draft file. Cite it as adopted 2007. Its Industrial
    Employment sub-context is separately authored — the PDF's own metadata
    names Timothy Kelley of Workplace History Organization — and the two
    appendices that matter come from it. See "The Market & Octavia statement"
    below.
  - San Francisco Planning Department, with Roland-Nawi Associates (2007),
    Carey & Company (2009) and consultants Katherine Petrin and Shayne E.
    Watson (2014–16), *Mission Dolores Neighborhood Historic Context
    Statement*, prepared for the Mission Dolores Neighborhood Association,
    adopted July 20, 2022 (104 pp.), source id
    `mission-dolores-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park, Inner Mission North, Inner Sunset and OMI, so the
    `SharedLinks.aspx` URL again returns an HTML shell; the REST content hash
    is once more the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/e312738442fad29bcb74b96538b857ca1a6e1bedd359bbfc0de2d4a255a1b7ae/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. See "The Mission
    Dolores statement" below.
  - William Kostura, *Van Ness Auto Row Support Structures: A Survey of
    Automobile-Related Buildings along the Van Ness Avenue Corridor*, prepared
    for the San Francisco Department of City Planning, adopted 2010 (73 pp.),
    source id `van-ness-auto-row-context-statement`. SF Planning lists it as
    "Van Ness Auto Row Support Structures (Adopted 2010)" and serves it from
    its own site, not the S3 archive or the M-Files vault, at
    `https://sfplanning.org/sites/default/files/documents/preserv/DPRforms/Van%20Ness%20Auto%20Row%20Context%20revised%20June%202010.pdf`
    — a plain fetch, no shell. Same author as the Inner Sunset statement. See
    "The Van Ness Auto Row survey" below.
  - Tim Kelley, *Origins of the Seven San Francisco Carnegie Branch Libraries
    1901-1921*, the context statement inside the January 2001 landmark
    nomination of the Carnegie branch libraries (43 pp.), source id
    `carnegie-libraries-context-statement`. On the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/774-Carnegie.pdf`.
    SF Planning lists it as "Carnegie Branch Libraries of San Francisco
    (Adopted 2001)". See "The Carnegie branch libraries nomination" below.
  - Michael R. Corbett, with a 2019 updated survey and evaluation by Katherine
    T. Petrin and Shayne E. Watson, *North Beach, San Francisco Historic
    Context Statement*, prepared for the Northeast San Francisco Conservancy,
    dated 31 January 2018 with revisions as of 8 October 2020, adopted 2022
    (269 pp.), source id `north-beach-context-statement`. SF Planning serves it
    from the S3 archive as a plain fetch, no vault shell:
    `https://sfplanning.s3.amazonaws.com/default/files/Preservation/hcs_north_beach.pdf`.
    It updates and supplements the 1982 North Beach Survey (Bloomfield, Kortum
    and Olmsted), which the Board of Supervisors adopted in 1999 and whose 212
    listed resources it reprints as Appendix B. See "The North Beach statement"
    below.
  - Donna Graves and Page & Turnbull, Inc., *San Francisco Japantown Historic
    Context Statement*, prepared for the San Francisco Planning Department as
    part of the Japantown Better Neighborhood Plan, May 2009 (112 pp.), source
    id `japantown-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park, Inner Mission North, Inner Sunset, OMI and Mission
    Dolores, and the REST content hash is once more the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/cdea4663bca8a535d9838ce5da267e475c7aab3aa11603092015f6c92a81de15/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. **SF Planning
    lists it as "Japantown Historic Context Statement (Revised 2011)" and serves
    the May 2009 file under that label**; the PDF's own metadata reads
    `Japantown Context Statement_FINAL 5-09.doc` and every page header reads
    "Final Draft". A separate, earlier "Japantown Draft Historic Context
    Statement" (April 2008) sits on the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/1862-San%20Francisco%20Japantown%20Better%20Neighborhood%20Plan%20Historic%20Context%204.11.08.pdf`
    and is **not** what the adopted listing points at. See "The Japantown
    statement" below.
  - William Kostura, *The West Slope of Russian Hill: A Historical Context and
    Inventory of Historic Resources for Residential Buildings around Lombard and
    Larkin Streets*, prepared for the Russian Hill Historic Resources Inventory
    Committee of the Northeast San Francisco Conservancy and funded by the David
    L. Klein, Jr. Foundation, 2006, revised 2009 (60 pp.), source id
    `russian-hill-context-statement`. SF Planning lists it as "Russian Hill
    Historic Context Statement (Adopted 2009)". Served from the same M-Files
    vault as Dogpatch, Glen Park, Inner Mission North, Inner Sunset, OMI,
    Mission Dolores and Japantown, and the REST content hash is once more the
    page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/9512011f20332fb5a06a66154d79cd3439701dbf664afb9f6e58f39ad205d0f4/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. Same author as
    the Inner Sunset statement and the Van Ness Auto Row survey. See "The
    Russian Hill statement" below.
  - Richard Brandi and Woody LaBounty (Western Neighborhoods Project),
    *San Francisco's Parkside District: 1905-1957 — A Historical Context
    Statement*, produced for the Mayor's Office of Economic and Workforce
    Development, March 2008, adopted 2008 (58 pp.), source id
    `parkside-context-statement`. SF Planning lists it as "San Francisco's
    Parkside District: A Historic Context Statement, 1905-1957 (Adopted 2008)".
    It is on the S3 archive and needs no vault dance — a plain fetch of
    `https://sfplanning.s3.amazonaws.com/archives/documents/4976-parkside-statement%20march%202008.pdf`
    returns the PDF, and it is born-digital InDesign, so `pdftotext -layout`
    gives clean text with no OCR damage anywhere. See "The Parkside statement"
    below.
  - William Kostura, architectural historian, with Kelley & VerPlanck LLC,
    *Historic Context Statement of the Oceanside: A Neighborhood of the Sunset
    District, San Francisco*, commissioned by SPEAK (Sunset Parkside Education
    and Action Committee) and funded by the Wallace Alexander Gerbode
    Foundation, the Historic Preservation Fund Committee and San Francisco
    Beautiful, May 2007, updated March 2010 (28 pp.), source id
    `oceanside-context-statement`. SF Planning lists it as "Historic Context
    Statement of the Oceanside: A Neighborhood of the Sunset District, San
    Francisco (Adopted 2012)". Served from the same M-Files vault as Dogpatch,
    Glen Park, Inner Mission North, Inner Sunset, OMI, Mission Dolores,
    Japantown and Russian Hill, and the REST content hash is again the page's
    own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/b36ba92f20d231a0ee387f5dd551d1f2837730f658bd0a0888d5eb7b6842e9c8/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. Same author as
    the Inner Sunset statement, the Van Ness Auto Row survey and the Russian
    Hill statement. See "The Oceanside statement" below.
  - Kelley & VerPlanck Historical Resources Consulting, *Showplace Square
    Survey, San Francisco, California — Final*, prepared for the San Francisco
    Planning Department, dated October 22, 2009, and the survey data table SF
    Planning published with it in May 2011, adopted 2011, source id
    `showplace-square-survey`. SF Planning lists it as "Showplace Square /
    Northeast Mission Historic Resource Survey (Adopted 2011)" and serves its
    six files from `default.sfplanning.org`, not the S3 archive or the M-Files
    vault: the 130-page context statement is at
    `http://default.sfplanning.org/Preservation/showplace_survey/Final_Context_10.22.09.pdf`,
    the 34-page survey data table at
    `.../Showplace_Sq_survey_data.pdf`, the two DPR 523 D district records at
    `.../Showplace_Brick.pdf` and `.../DPR523D-ShowplaceIE-area.pdf`, and the
    ratings key and status-code key at `.../Key-Ratings-CHRSC-CR.pdf` and
    `.../01_CHRSC_Codes_v3.pdf`. Pages cite the landing page,
    `https://sfplanning.org/showplace-squarenortheast-mission-historic-resource-survey`,
    which links all six. See "The Showplace Square survey" below.
  - Architectural Resources Group (Stacy A. Farr and Sarah Hahn), *The
    Panama-Pacific International Exposition and the Development of the Marina
    District Historic Context Statement*, prepared for the San Francisco
    Planning Department, 100% Draft December 14, 2022, adopted by the Historic
    Preservation Commission May 17, 2023 (73 pp.), source id
    `ppie-marina-context-statement`. SF Planning lists it as "The
    Panama-Pacific International Exposition and the Development of the Marina
    District (Adopted 2023)". Served from the same M-Files vault as Dogpatch,
    Glen Park, Inner Mission North, Inner Sunset, OMI, Mission Dolores,
    Japantown, Russian Hill and the Oceanside, and the REST content hash is
    again the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/310413eff3ae729205ca8130226e686066db73c3e3b91bf14c9c8acc64e04583/content`
    — while the `SharedLinks.aspx` form is what a page cites. The cover and
    every page header read **100% Draft**; SF Planning's listing page carries
    it under the adopted statements, so this is the adopted file. See "The PPIE
    and Marina district statement" below.
  - San Francisco Planning Department (Melanie Bishop, Assistant Preservation
    Planner, with Susan Parks and Marcelle Boudreaux), *Earthquake Shacks Theme
    Document*, a theme of the Residential Historic Context Statement's
    Single-Family sub-context, adopted November 17, 2021 (43 pp.), source id
    `earthquake-shacks-theme-document`. SF Planning lists it as "Earthquake
    Shacks Theme Document (Adopted 2021)". Served from the same M-Files vault
    as Dogpatch, Glen Park, Inner Mission North, Inner Sunset, OMI, Mission
    Dolores, Japantown, Russian Hill, the Oceanside and PPIE, and the REST
    content hash is again the `accesskey` in the `SharedLinks.aspx` URL the
    issue carries —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/2fe3a3f72802df35d361d40f98655118df9cad6b56e83c7a9851e6a776647236/content`
    — while the `SharedLinks.aspx` form is what a page cites. Born-digital
    Word-to-PDF; `pdftotext -layout` reads it cleanly with no OCR damage. See
    "The Earthquake Shacks theme document" below.
  - San Francisco Planning Department (Mary Brown, preservation planner, 2013; Susan Parks,
    senior preservation planner, 2015; with consultants at ICF and further edits in 2021),
    *Neighborhood Commercial Buildings, 1865-1965, Historic Context Statement*, submitted
    9 June 2021, adopted 2 November 2022 (153 pp.), source id
    `neighborhood-commercial-context-statement`. SF Planning lists it as "Neighborhood
    Commercial Buildings, 1865-1965, Historic Context Statement (Adopted 2022)". Served
    from the same M-Files vault as Dogpatch, Glen Park, Inner Mission North, Inner Sunset,
    OMI, Mission Dolores, Japantown, Russian Hill, the Oceanside, PPIE and the earthquake
    shacks, and the REST content hash is again the `accesskey` from the `SharedLinks.aspx`
    URL —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/6e02d03c979da663645a63b156e861fca44d7f96ecca9ad8192c0828493bf7fe/content`
    — while the `SharedLinks.aspx` form is what a page cites. Born-digital; `pdftotext
    -layout` reads it cleanly. The document calls itself the "Storefront context
    statement" throughout. See "The Neighborhood Commercial Buildings statement" below.
  - Page & Turnbull (Barrett Reiter, primary author; Christina Dikas,
    principal-in-charge; Ruth Todd, advisory principal), *Large Apartment Buildings
    (1900-1978) Citywide Historic Context Statement*, prepared for SF Planning
    (Melanie Bishop, senior preservation planner) and adopted 20 November 2024
    (92 pp.), source id `large-apartment-context-statement`. SF Planning lists it as
    "Large Apartment Buildings (1900-1978) (Adopted 2024)". Served from the same
    M-Files vault as the rest, and the REST content hash is again the `accesskey`
    from the `SharedLinks.aspx` URL —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/e1d453244d8c521f9aec9bd32702c27972590dac90de36e093cca092a2a122d2/content`
    — while the `SharedLinks.aspx` form is what a page cites. Born-digital;
    `pdftotext -layout` reads it cleanly. See "The Large Apartment Buildings
    statement" below.
  - ICF (Jon Rusch, lead author; Eleanor Cox, technical reviewer), *Flats and Small
    Apartment Buildings (1915-1978) Citywide Historic Context Statement*, prepared
    for SF Planning, submitted 10 June 2021 and adopted 18 January 2023 (98 pp.),
    source id `flats-small-apartments-context-statement`. SF Planning lists it as
    "Flats and Small Apartment Buildings (1915-1978) Historic Context Statement
    (Adopted 2023)". Same M-Files vault, and the REST content hash is again the
    `accesskey` from the `SharedLinks.aspx` URL —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/c79390b0b4063814ff373c248a22ace4b2f0bbd5a1bc27818daf4a43b8661fb3/content`
    — while the `SharedLinks.aspx` form is what a page cites. Born-digital;
    `pdftotext -layout` reads it cleanly. It is the companion volume to the Large
    Apartment Buildings statement and the two cross-reference each other. See "The
    Flats and Small Apartment Buildings statement" below.
  - Christopher VerPlanck and Donna Graves, *San Francisco New Deal Historic
    Context Statement: Rebuilding the City, 1933 to 1943*, San Francisco Planning
    Department and San Francisco Heritage, adopted 1 March 2023 (244 pp.), source
    id `new-deal-context-statement`. SF Planning lists it as "San Francisco New
    Deal – Rebuilding the City: 1933 to 1943 (Adopted 2023)". Same M-Files vault,
    and the REST content hash is again the `accesskey` from the
    `SharedLinks.aspx` URL —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/03b7d76ed3d5b9b7a48457e4bc99930486a45f8e13f8b9955e56fcfd504e15a7/content`
    — while the `SharedLinks.aspx` form is what a page cites. Born-digital
    (Acrobat PDFMaker from Word); `pdftotext -layout` reads its thirteen project
    tables cleanly with no OCR damage. See "The New Deal statement" below.
  - Nina Bogdan, *Russian American Historic Context Statement*, San Francisco
    Planning Department (Melanie M. Bishop, senior preservation planner), adopted
    by the Historic Preservation Commission 15 October 2025 (169 pp.), source id
    `russian-american-context-statement`. SF Planning publishes it at
    `https://sfplanning.org/node/3132`, which is what a page cites; the file
    itself is in the same M-Files vault as Dogpatch and the rest, and the REST
    content hash is once again the `accesskey` in that page's own
    `SharedLinks.aspx` link —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/a4c9e2258c0a9586ebfa07e9c14ac5da382f41f2828dba7ea4c926ec8ef20c12/content`.
    Born-digital (Acrobat PDFMaker from Word), so its footnote markers are set
    off by a space and manufacture no phantom addresses. See "The Russian
    American citywide statement" below.
  - San Francisco Planning Department, *Architecture, Planning, and Preservation
    Professionals: A Collection of Biographies*, citywide historic context
    statement, adopted 17 November 2021, updated 30 December 2025, source id
    `architecture-preservation-professionals-biographies`. Issue #86. **One
    entry, eight PDFs**: volumes A–C (118 pp.), D–F (56 pp.), G–I (57 pp.),
    J–L (52 pp.), M–O (79 pp.) and P–R (60 pp.) are read; S–U and V–Z are not. Same M-Files vault, one
    `accesskey` per volume, all nine listed in the section "The Architecture,
    Planning & Preservation Professionals biographies" below along with the
    one-liner that extracts them from the landing page. Department staff work
    with no named consultant, so cite the Planning Department.
  - Kelley & VerPlanck Historical Resources Consulting, *Bayview-Hunters Point
    Area B Survey: Town Center Activity Node — Historic Context Statement*,
    prepared for the San Francisco Redevelopment Agency, adopted February 11,
    2010 (197 pp.), source id `bvhp-area-b-context-statement`.
  - San Francisco Planning Department (Jonathan Lammers, project manager),
    *Central SoMa Historic Context Statement & Historic Resource Survey*,
    adopted by the Historic Preservation Commission March 16, 2016, Motion No.
    0277, Case No. 2011.1356E (115 pp.), source id
    `central-soma-context-statement`. The survey adopted with it — the
    property information catalog and the survey results table, which are in
    the hearing packet rather than the statement — is cited separately as
    `central-soma-survey`
    (`https://sfplanning.s3.amazonaws.com/commissions/hpcpackets/Central%20SoMa.pdf`,
    548 pp.). See "The Central SoMa statement" below.
  - San Francisco Planning Department, *Central Waterfront Cultural Resources
    Survey: Summary Report and Draft Context Statement*, prepared with the
    Central Waterfront Survey Advisory Committee, San Francisco Architectural
    Heritage, the Dogpatch Neighborhood Association and Page & Turnbull,
    Architects, October 2000 – October 2001, adopted 2001 (43 pp.), source id
    `central-waterfront-context-statement`. Listed on the SF Planning page as
    "Central Waterfront Survey and Context Statement (Adopted 2001)". See
    "The Central Waterfront statement" below.
  - Michael R. Corbett, *Corbett Heights, San Francisco (Western Part of
    Eureka Valley) Historic Context Statement*, prepared for Corbett Heights
    Neighbors and funded by the Historic Preservation Fund Committee, adopted
    by the Historic Preservation Commission 16 August 2017, Motion No. 0314,
    Case No. 2015-006003SRV (261 pp.), source id
    `corbett-heights-context-statement`. The PDF is served from
    `default.sfplanning.org`, not the S3 archive:
    `http://default.sfplanning.org/Preservation/CorbettHeightsHCS/hp_corbett_hcs_HCS_FINAL-081617.pdf`
    (there is a May 2017 draft alongside it — take the FINAL). See "The
    Corbett Heights statement" below.
  - Christopher VerPlanck, *Dogpatch Historic District Survey* (description of
    the neighborhood, context statement, illustrations and survey forms),
    September 2001, adopted 2001 (35 pp.), source id
    `dogpatch-context-statement`. Listed on the SF Planning page as "Dogpatch
    Historic Context Statement (Adopted 2001)". It is **not** on the S3
    archive; SF Planning serves it from an M-Files vault, and the
    `SharedLinks.aspx` URL returns an HTML shell, not the PDF. The file itself
    is at the REST path that page's script names —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/3e8b29b9c2a36962ffa191a884c1aabb534f7de60b3808d9f8d7bfd966aa6d57/content`
    — while the `SharedLinks.aspx` form is what a page cites. See "The Dogpatch
    survey" below.
  - Christopher VerPlanck (VerPlanck Historic Preservation Consulting), *Duboce
    Triangle Historic Context Statement*, prepared for the Duboce Triangle
    Neighborhood Association, dated August 26, 2022, adopted 2022 (181 pp.),
    source id `duboce-triangle-context-statement`. The PDF is on the S3 archive
    at
    `https://sfplanning.s3.amazonaws.com/default/files/Preservation/DuboceTriangleHCS/preserv_duboce_triangleHCS-draft.pdf`.
    The cover and every page header read **DRAFT**, and the SF Planning listing
    page carries it under "Duboce Triangle Historic Context Statement (Adopted
    2022)"; there is no non-draft file. Cite it as adopted 2022 and say the file
    is the draft. See "The Duboce Triangle statement" below.
  - Elaine B. Stiles, *Eureka Valley Historic Context Statement*, prepared for
    the Eureka Valley Neighborhood Association with the San Francisco Historic
    Preservation Fund Committee and the Planning Department, adopted by the
    Historic Preservation Commission December 20, 2017 (260 pp.), source id
    `eureka-valley-context-statement`. The PDF is served from
    `default.sfplanning.org`, not the S3 archive:
    `http://default.sfplanning.org/Preservation/EurekaValleyHCS/hp_eureka_valley_hcs_HCS_FINAL-122017.pdf`
    (there is an April 2017 review draft alongside it — take the FINAL). **The
    cover of the FINAL carries the adoption line, but every page header still
    reads "DRAFT ‐ Eureka Valley Historic Context Statement / May 2017."** Cite
    it as adopted 2017. See "The Eureka Valley statement" below.
  - Carey & Co., Inc., *Historic Resources Evaluation: Glen Park Community
    Plan*, prepared for PBS&J, dated December 21, 2010, adopted 2011 (118 pp.),
    source id `glen-park-context-statement`. **It is not titled a context
    statement** — it is the CEQA historic resources evaluation for the Glen
    Park Community Plan EIR, containing a context statement as one of its four
    tasks — and SF Planning lists it as "Glen Park Historic Context Statement
    (Adopted 2011)". SF Planning serves it from the same M-Files vault as the
    Dogpatch survey, so the `SharedLinks.aspx` URL returns an HTML shell; the
    file itself is at the REST path
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/e21915779d1b8ac21bb5023f7b6d453afaec3018897014eb32cd699ef9af3fc3/content`
    while the `SharedLinks.aspx` form is what a page cites. See "The Glen Park
    evaluation" below.
  - Kelley & VerPlanck Historical Resources Consulting (Tim Kelley and
    Christopher VerPlanck), *India Basin Survey, San Francisco, California —
    Final Report*, prepared for the Bayview Historical Society, dated May 1,
    2008, adopted 2008 (120 pp.), source id `india-basin-context-statement`.
    Listed on the SF Planning page as "India Basin Survey and Context Statement
    (Adopted 2008)". It is on the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/4049-Final_India%20Basin_05.01.08.pdf`.
    Same consultants as the Bayview-Hunters Point Area B statement two years
    later, and the two overlap on the three India Basin buildings that already
    had pages here. See "The India Basin survey" below.
  - San Francisco Planning Department, *Inner Mission North 1853-1943 Context
    Statement* (62 pp., dated on its own title page "October 2001 – September
    2005"; SF Planning's listing page files it as adopted 2004), source id
    `inner-mission-north-context-statement`. Prepared under a series of
    Certified Local Government grants documenting the northern Mission in
    three successive survey areas (2001–02, 2003–04, 2005–06). Served from the
    same M-Files vault as the Dogpatch survey and the Glen Park evaluation, so
    the `SharedLinks.aspx` URL again returns an HTML shell; unlike those two,
    the REST content URL's hash *is* the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/ef5726f8f01317048294fa4befc3151c63c7d0f43ec4a26cbf5c21877a313274/content`
    — confirmed from the `SharedLinks.aspx` page's own markup rather than
    assumed. See "The Inner Mission North statement" below.
  - William Kostura, *The Inner Sunset: A Historic Context Statement*,
    prepared for the San Francisco Office of Economic and Workforce
    Development, the Historic Preservation Fund Committee, and Inner Sunset
    Park Neighbors, adopted 2024 (238 pp.), source id
    `inner-sunset-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park and Inner Mission North, so the `SharedLinks.aspx`
    URL again returns an HTML shell; the REST content hash is once more the
    page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/9971e8675ef958ced768dcf473ae90d4f57de4db30ba58a6056473462e5f67da/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. See "The Inner
    Sunset statement" below.
  - Richard Brandi and Woody LaBounty (Western Neighborhoods Project), *San
    Francisco's Ocean View, Merced Heights, and Ingleside (OMI) Neighborhoods,
    1862-1959: A Historical Context Statement*, prepared for the San Francisco
    Historic Preservation Fund Committee, adopted January 2010 (64 pp.),
    source id `omi-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park, Inner Mission North and Inner Sunset, so the
    `SharedLinks.aspx` URL again returns an HTML shell; the REST content hash
    is once more the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/2d0ca8733f531763d1037c5664cf0854ee05d0a478351f4393e05b76d660539c/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. See "The OMI
    statement" below.
  - Page & Turnbull, Inc., *Historic Context Statement: Market and Octavia
    Neighborhood Plan Area, San Francisco, California*, endorsed by the
    Landmarks Preservation Advisory Board 19 December 2007 (136 pp.), source id
    `market-octavia-context-statement`. On the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/4688-M%26O_Context-LPAB121907.pdf`.
    Every page footer reads "Draft Endorsed by Landmarks Preservation Advisory
    Board on December 19, 2007"; the SF Planning listing page carries it as
    "Market Octavia Plan Area Historic Context Statement (Adopted 2007)" and
    there is no non-draft file. Cite it as adopted 2007. Its Industrial
    Employment sub-context is separately authored — the PDF's own metadata
    names Timothy Kelley of Workplace History Organization — and the two
    appendices that matter come from it. See "The Market & Octavia statement"
    below.
  - San Francisco Planning Department, with Roland-Nawi Associates (2007),
    Carey & Company (2009) and consultants Katherine Petrin and Shayne E.
    Watson (2014–16), *Mission Dolores Neighborhood Historic Context
    Statement*, prepared for the Mission Dolores Neighborhood Association,
    adopted July 20, 2022 (104 pp.), source id
    `mission-dolores-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park, Inner Mission North, Inner Sunset and OMI, so the
    `SharedLinks.aspx` URL again returns an HTML shell; the REST content hash
    is once more the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/e312738442fad29bcb74b96538b857ca1a6e1bedd359bbfc0de2d4a255a1b7ae/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. See "The Mission
    Dolores statement" below.
  - William Kostura, *Van Ness Auto Row Support Structures: A Survey of
    Automobile-Related Buildings along the Van Ness Avenue Corridor*, prepared
    for the San Francisco Department of City Planning, adopted 2010 (73 pp.),
    source id `van-ness-auto-row-context-statement`. SF Planning lists it as
    "Van Ness Auto Row Support Structures (Adopted 2010)" and serves it from
    its own site, not the S3 archive or the M-Files vault, at
    `https://sfplanning.org/sites/default/files/documents/preserv/DPRforms/Van%20Ness%20Auto%20Row%20Context%20revised%20June%202010.pdf`
    — a plain fetch, no shell. Same author as the Inner Sunset statement. See
    "The Van Ness Auto Row survey" below.
  - Tim Kelley, *Origins of the Seven San Francisco Carnegie Branch Libraries
    1901-1921*, the context statement inside the January 2001 landmark
    nomination of the Carnegie branch libraries (43 pp.), source id
    `carnegie-libraries-context-statement`. On the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/774-Carnegie.pdf`.
    SF Planning lists it as "Carnegie Branch Libraries of San Francisco
    (Adopted 2001)". See "The Carnegie branch libraries nomination" below.
  - Michael R. Corbett, with a 2019 updated survey and evaluation by Katherine
    T. Petrin and Shayne E. Watson, *North Beach, San Francisco Historic
    Context Statement*, prepared for the Northeast San Francisco Conservancy,
    dated 31 January 2018 with revisions as of 8 October 2020, adopted 2022
    (269 pp.), source id `north-beach-context-statement`. SF Planning serves it
    from the S3 archive as a plain fetch, no vault shell:
    `https://sfplanning.s3.amazonaws.com/default/files/Preservation/hcs_north_beach.pdf`.
    It updates and supplements the 1982 North Beach Survey (Bloomfield, Kortum
    and Olmsted), which the Board of Supervisors adopted in 1999 and whose 212
    listed resources it reprints as Appendix B. See "The North Beach statement"
    below.
  - Donna Graves and Page & Turnbull, Inc., *San Francisco Japantown Historic
    Context Statement*, prepared for the San Francisco Planning Department as
    part of the Japantown Better Neighborhood Plan, May 2009 (112 pp.), source
    id `japantown-context-statement`. Served from the same M-Files vault as
    Dogpatch, Glen Park, Inner Mission North, Inner Sunset, OMI and Mission
    Dolores, and the REST content hash is once more the page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/cdea4663bca8a535d9838ce5da267e475c7aab3aa11603092015f6c92a81de15/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. **SF Planning
    lists it as "Japantown Historic Context Statement (Revised 2011)" and serves
    the May 2009 file under that label**; the PDF's own metadata reads
    `Japantown Context Statement_FINAL 5-09.doc` and every page header reads
    "Final Draft". A separate, earlier "Japantown Draft Historic Context
    Statement" (April 2008) sits on the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/1862-San%20Francisco%20Japantown%20Better%20Neighborhood%20Plan%20Historic%20Context%204.11.08.pdf`
    and is **not** what the adopted listing points at. See "The Japantown
    statement" below.
  - William Kostura, *The West Slope of Russian Hill: A Historical Context and
    Inventory of Historic Resources for Residential Buildings around Lombard and
    Larkin Streets*, prepared for the Russian Hill Historic Resources Inventory
    Committee of the Northeast San Francisco Conservancy and funded by the David
    L. Klein, Jr. Foundation, 2006, revised 2009 (60 pp.), source id
    `russian-hill-context-statement`. SF Planning lists it as "Russian Hill
    Historic Context Statement (Adopted 2009)". Served from the same M-Files
    vault as Dogpatch, Glen Park, Inner Mission North, Inner Sunset, OMI,
    Mission Dolores and Japantown, and the REST content hash is once more the
    page's own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/9512011f20332fb5a06a66154d79cd3439701dbf664afb9f6e58f39ad205d0f4/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. Same author as
    the Inner Sunset statement and the Van Ness Auto Row survey. See "The
    Russian Hill statement" below.
  - Richard Brandi and Woody LaBounty (Western Neighborhoods Project),
    *San Francisco's Parkside District: 1905-1957 — A Historical Context
    Statement*, produced for the Mayor's Office of Economic and Workforce
    Development, March 2008, adopted 2008 (58 pp.), source id
    `parkside-context-statement`. SF Planning lists it as "San Francisco's
    Parkside District: A Historic Context Statement, 1905-1957 (Adopted 2008)".
    It is on the S3 archive and needs no vault dance — a plain fetch of
    `https://sfplanning.s3.amazonaws.com/archives/documents/4976-parkside-statement%20march%202008.pdf`
    returns the PDF, and it is born-digital InDesign, so `pdftotext -layout`
    gives clean text with no OCR damage anywhere. See "The Parkside statement"
    below.
  - William Kostura, architectural historian, with Kelley & VerPlanck LLC,
    *Historic Context Statement of the Oceanside: A Neighborhood of the Sunset
    District, San Francisco*, commissioned by SPEAK (Sunset Parkside Education
    and Action Committee) and funded by the Wallace Alexander Gerbode
    Foundation, the Historic Preservation Fund Committee and San Francisco
    Beautiful, May 2007, updated March 2010 (28 pp.), source id
    `oceanside-context-statement`. SF Planning lists it as "Historic Context
    Statement of the Oceanside: A Neighborhood of the Sunset District, San
    Francisco (Adopted 2012)". Served from the same M-Files vault as Dogpatch,
    Glen Park, Inner Mission North, Inner Sunset, OMI, Mission Dolores,
    Japantown and Russian Hill, and the REST content hash is again the page's
    own `accesskey` —
    `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/b36ba92f20d231a0ee387f5dd551d1f2837730f658bd0a0888d5eb7b6842e9c8/content`
    — confirmed from the `SharedLinks.aspx` page's own markup. Same author as
    the Inner Sunset statement, the Van Ness Auto Row survey and the Russian
    Hill statement. See "The Oceanside statement" below.
  - Kelley & VerPlanck Historical Resources Consulting, LLC, prepared for Page
    & Turnbull, Inc., *South of Market Area Historic Context Statement*,
    FINAL, June 30, 2009 (118 pp.), source id `south-of-market-hcs`. SF
    Planning lists it as "South of Market Area Historic Context Statement
    (Adopted 2011)". On the S3 archive at
    `https://sfplanning.s3.amazonaws.com/archives/documents/372-SOMA_Historic_Context_Statement_06-30-2009.pdf`
    — a plain fetch, no vault shell. Carries no appendix inventory table of
    its own; its per-property DPR 523 A/B/D forms from Page & Turnbull's own
    "South of Market Area Plan Survey" (1,128 properties surveyed, 165 with
    523B forms) are referenced throughout as "attached" but are not in this
    PDF and were not located — a separate acquire pass, the same shape as
    issue #115 for the Market & Octavia survey, would be a much larger yield.
    See "The South of Market statement" below. **Located and read 2026-10-21**
    — next entry.
  - San Francisco Planning Department, assisted by Page & Turnbull, Inc.,
    *South of Market Area Historic Resource Survey* (the Eastern
    Neighborhoods SoMa Area Plan and Western SoMa Community Plan survey,
    2007–2010; findings adopted by the HPC 16 February 2011, Resolution
    No. 103), its "List of Surveyed Properties, sorted by Street Address"
    (122 pp.), page source id `soma-historic-resource-survey`. Listed on the
    Planning archive page
    `https://sfgov.org/sfplanningarchive/south-market-area-historic-resource-survey`;
    the files are plain fetches under
    `https://default.sfplanning.org/Preservation/soma_survey/` and
    `https://default.sfplanning.org/GIS/SouthSoMa/Docs/`. See "The South of
    Market survey table" below.
  - The survey's five DPR 523D **district records**: Sixth Street
    Lodginghouse (Anne Bloomfield, 1997, transcribed by N. Moses Corrette,
    2010), Bluxome and Townsend Warehouse, South End Historic District
    Addition and South Park (Christina Dikas, Page & Turnbull, 2009), and
    Western SoMa Light Industrial and Residential (Dikas and Corrette,
    2009–2010) — 223 pages, one findings file, a page source id each. See
    "The South of Market survey's district records" below.
- **Shape of the yield.** Two very different parts, and both are worth the
  pass:
  - **Appendix A, Table 1** is a per-property inventory — 159 rows carrying an
    APN, an address, a one-line description of the building, ratings from the
    earlier surveys (Here Today 1968, the 1976 citywide architectural survey,
    Article 10, the UMB survey, Carey & Company's South Bayshore survey) and a
    provisional California Register status code. This is structured data; parse
    it from the PDF's word positions rather than from `pdftotext` lines, or the
    superscript in "3<sup>rd</sup> Street" lands in the next row's address
    column.
  - **The narrative chapters** name maybe forty addresses with a real story
    attached, scattered through 190 pages of district history that names none.
    That is the normal ratio; see AGENTS.md → "Mining a corpus."
- **Cautions:**
  - **The addresses in the table are the survey's, not the city's.** Follow the
    APN, not the printed address, and check both against EAS: this one gives
    1420 Phelps Street for a parcel EAS calls 1450, 1773–75 Newcomb Avenue for
    a parcel on McKinnon, 5051 Third Street for the parcel EAS numbers 5075,
    and 1015 Third Street in its recommendations for the 5015 Third Street of
    its own table. Several APNs have since been retired.
  - **The status codes are provisional.** The report says so itself: they were
    assigned on architectural criteria alone. Its own recommendations define
    what the two "3" codes mean here — the 84 rows coded `3CS` are the
    properties it found may be eligible for the California Register under
    Criterion 3, and the rows coded `3S` are the properties it put forward as
    potential National Register or City Landmark listings. It never defines the
    Carey & Company or UMB rating scales, so record those without a gloss.
  - **The report contradicts itself in places** — 4408–42 Third Street is an
    Italianate commercial block in the table and a 1946 Streamline Moderne
    building in the text; 1552 Palou Avenue is an Eastlake farmhouse in one and
    a Queen Anne dwelling in the other. State the disagreement; don't
    adjudicate it.
  - Condition notes ("abandoned", "demolished") are as of 2009, and the
    assessor sometimes disagrees now.
- **The Central SoMa statement is shaped differently, and its inventory is not
  in it.** The adopted statement is 115 pages of narrative with no property
  table at all; the survey's per-property records live in the Historic
  Preservation Commission's adoption packet, which reprints the statement and
  then adds them. Read the packet, not just the statement.
  - **Packet pages 126–253 are the property information catalog**: one page per
    surveyed building, with the APN, the address, the year built, the proposed
    status code and Article 11 rating, the eligible district, and then the
    architect, historic name, style, frame, cladding, roofline, windows,
    ornament, integrity and the 1913 and 1950 Sanborn uses. 75 buildings.
  - **Packet pages 254–481 are the survey results table**, one row per parcel
    in the whole plan area — 1,004 of them. It is printed as six column-groups
    of 38 pages each (254, 292, 330, 368, 406, 444 are the group starts), so
    the columns for one parcel are spread across six pages. Parse it from word
    positions: rows are bottom-aligned, a row's band runs from just past the
    previous MAPBLKLOT anchor's y to its own, the first row of every page puts
    its wrapped opening line at y≈83.8 (above every anchor, below the y=74
    header), and the same band on the matching page of each group is the same
    parcel. Verified against the catalog: architect, historic name, style and
    frame agree on every property the two share.
  - **Take the short columns, not the long ones.** The join is exact but the
    wide free-text columns (ornament, windows, planning notes) overflow their
    column bounds and come back clipped. The catalog has the same fields laid
    out cleanly for the 75 buildings it covers; use it there and take only
    codes, ratings, names, styles and framing from the table.
  - **It contradicts itself between the two.** 633 Folsom Street is 6Z in the
    catalog and 3CS in the results table; 12 Mint Plaza is 6L and 6Z; 66 Mint
    Street is 3CD and 3CB. The catalog also splits a code the table combines
    (`1S, 3CD` against `3CB`). Record both and say which is which.
  - **The narrative contradicts itself too**: the Waldorf lodging house that
    survived 1906 is at 24–26 5th Street in one passage and 44–48 5th Street
    everywhere else; the California Casket Company building is 943 Mission in
    one and 959–965 Mission in the rest; the Central Hotel is 566–586 3rd
    Street twice and 576–586 once; the Southern Police Station is 360 4th
    Street throughout and 350 in a caption; the A. Carlisle building is 1948 in
    the text and 1947 in the recommendations.
  - **Most of the plan area was surveyed before.** For 386 of the parcels the
    only thing this document adds is which earlier survey covered them, and for
    33 it records nothing at all — those get no citation, because a page does
    not cite a source that told it nothing.
  - **A results-table row can describe a building that is gone.** 942 Mission
    Street is coded 6Z for a two-storey warehouse demolished in 2012; the
    assessor dates the hotel there now to 2015. Where the survey's year built
    and the roll's disagree the page states both.
**The Central Waterfront statement has no inventory in it at all, and that is
not a truncated download.** The archived PDF is the 43-page summary report and
context statement. Its table of contents promises eight appendices; six of them
are present only as one-line cover sheets. What is actually in the file:
- **Appendix C** — four maps (survey boundary, street names and the Dogpatch,
  P.G.&E. and Pier 70 sub-areas, the 1899 Sanborn, and the Bethlehem Steel
  general plan of 1957 with the Pier 70 building numbers).
- **Appendix E** — a one-page table of general periods of development.
- **Appendix F** — the definitions of the National Register status codes the
  survey used (1S, 2, 3B, 3D, 3S, 4D2, 4D5, 4R, 4S1, 4S2, 4X, 5S3, 5D1, 5N,
  5B1, 6Z1). Definitions only; no property is assigned one here.
- **Appendices A, B, D, G and H** — cover sheets. The DPR 523 forms, the NR
  Status Code Matrix, the Station A forms and Christopher VerPlanck's Dogpatch
  Historic Resource Survey and its own status-code matrix are all elsewhere.
  So **no per-property status code can be taken from this document.** The body
  gives them only by district and only as a majority ("the majority of
  resources in the Dogpatch neighborhood have been identified as 5D1"), which
  is not a finding about any one building — don't assign it to one. VerPlanck's
  Dogpatch survey is listed separately on the same SF Planning page as
  *Dogpatch Historic Context Statement*; the forms are the thing to go after
  when that one is read.
- **The addresses are in the narrative, and there are nine of them.** Two
  paragraphs on small oil companies and small Art Deco industrial buildings
  name four Third Street and 18th Street addresses as type examples; two more
  paragraphs on early dwellings name five. Everything else the report discusses
  is identified by Pier 70 building number (101, 102, 104, 105, 108, 109, 113,
  114, 116, 117, 118, 21, 38 — from a 1957 Bethlehem Steel plan, not a street
  grid) or by intersection: the California Canneries building at Minnesota and
  18th, the American Barrel Company at Sierra (22nd) and Illinois, the Western
  Sugar Refinery remnant at the foot of 23rd Street, the du Pont powder
  magazine at Maryland and Humboldt, the Union Iron Works administration
  building and Weeks & Day powerhouse at Illinois and 20th. None of those
  carries a street number and none of them became a page.
- **Cautions specific to it:**
  - **A named address can be a site, not a building.** 550 18th Street and
    2075 Third Street are one parcel (3994044), and the small oil-company
    buildings the survey pointed at are gone — the roll dates what stands there
    now to 2008 and Planning codes the parcel C. That address is documented as
    site history, not as a surveyed building.
  - **It contradicts itself on 718 22nd Street.** The text describes the
    dwelling at 718; footnote 32 and the bibliography both cite the DPR 523B
    form for it as "118 22nd Street". There is no 118 22nd Street in EAS. Both
    readings are on the page.
  - **Its dates run 20 to 30 years earlier than the assessor's.** The roll
    gives 1900 for four of these dwellings; the survey gives 1872, 1876, circa
    1875 and circa 1884. 1900 is the roll's default for a building it can't
    date, so the disagreement is worth recording rather than resolving.
  - **"Outside Dogpatch" means outside the 2001 survey's Dogpatch boundary.**
    Three of the buildings it files that way — 670–674 Tennessee, 2476–2478
    and 2636–2638 Third — are inside the Article 10 Dogpatch Historic District
    today. Don't read the survey's placement as a statement about the district.
  - Street renamings are given in passing and are worth keeping: Kentucky
    Street became Third Street, Sierra Street became 22nd Street, and the
    east-west streets were numbered in the first years of the 20th century.
**The Corbett Heights statement has three inventories and none of them is an
appendix table of the usual kind.** The document is a narrative history with
its address-level findings scattered across five places, and they disagree with
each other often enough that the disagreements are half the yield:
- **Section VI.B, "Potentially Significant Resources"** (pp. 188–189) — 48
  addresses with an estimated date and a one-line style. The report says in the
  same breath that it is *not a survey*, that the list is conservative rather
  than exhaustive, and that omission from it means nothing. Every page that
  carries a row from it says so.
- **Appendix F reprints two earlier surveys.** The 1968 Junior League *Here
  Today* listing (21 addresses with a one-line identifier) was adopted by the
  Board of Supervisors under Resolution No. 268-70, so Planning counts those
  buildings as individual historic resources — that is the one place in this
  document with real regulatory weight. The 1976 Department of City Planning
  architectural survey (74 rows) gives a block and lot, an address, and a
  rating of 0–5 where a second number is a reviewer's revision; it was never
  adopted. Appendix F also carries the two City Landmarks in the area,
  No. 79 (Miller-Joost House, 3224 Market) and No. 80 (Nobby Clarke Mansion,
  250 Douglass), both designated 7 December 1975.
- **Two "Partial List of Buildings" tables** (pp. 78 and 142) are the best
  thing in it — 23 buildings of 1860–1906 and 15 of 1906–1945 with a date and
  a named architect, contractor or builder drawn from *California Architect and
  Building News*, the historian Gary Goss's files and the 1900 census. **Their
  owner column is dropped on the way in**, per the privacy rules; the
  architects and contractors are kept.
- **The rest is in figure captions.** Roughly forty more dates and styles
  appear only under photographs, and several of them contradict the tables.
- **Cautions:**
  - **The 1976 block and lot are 1976's.** Nineteen of its 96 parcels no longer
    exist in EAS, and several that do have been re-lotted so the old lot now
    points at a different building: 2655/22 is printed "1262 Clayton" and
    resolves to 1272; 2656/27 is printed "3090 Market" and resolves to 3088;
    2654/8 is printed "48 Mars" and resolves to 52; 2625/18 is printed "2
    Douglass" and resolves to 7 Ord. Match on the printed address, record the
    printed block and lot beside it as `apn_as_surveyed`, and let a reader see
    both.
  - **It contradicts itself on dates.** 99 Ord Street is 1931 in the text and
    1932 in the potentially-significant list; 312 Caselli is 1894 in a caption
    and 1893 in the list; 64–68 Douglass is 1908 in a caption and 1909 in the
    architects' table; 4789 Nineteenth is 1908 in the table and 1909 in the
    text. Moody's candy factory is at 4655 Eighteenth in one passage and 4653
    in another, and the Coffin row on Caselli is seven houses in the text and
    eight in the builder's own advertisement. All of these are on the pages as
    stated disagreements.
  - **Its dates run ahead of the assessor's, and the roll's 1900 is a
    placeholder.** Where the two disagree the page shows the roll in the
    `Built …` tag and the report's date as `building.completed`, with the
    conflict named in `unknowns`.
  - **Condominium conversion has eaten a lot of this area.** Fifteen of the
    parcels the report names are now condominium APNs the roll gives 0 lot
    area, so AGENTS.md holds them back — including three of the buildings the
    1968 survey listed.
  - **It names San Francisco addresses well outside the neighborhood**, as the
    other work of the architects who built in it (the Chancellor Hotel, the
    Native Sons Building, the James Lick Baths, the Chateau Tivoli) and as the
    house of the man who subdivided it. Those are documented as building
    credits on their own pages, not as anything the statement surveyed.
**The Dogpatch survey is the report the Central Waterfront statement points at,
and it stops one section short of its own inventory.** Its table of contents
promises four sections and the PDF carries three: the description of the
neighborhood, the context statement, and the illustrations. **Section 4,
"Dogpatch Historic District Survey Forms," is not in the file** — pages 30–35
are figures and the document ends there. So this one, like the Central
Waterfront statement, assigns no status code to any single building, and the
DPR 523B forms it cites in its own footnotes are still elsewhere.
- **What is in it is narrative, and dense with numbers.** The two prose
  sections name 90 distinct numbered San Francisco addresses in 28 pages, a far
  higher rate than the other statements here — the description section alone
  lists the neighborhood's builders address by address, and its non-contributor
  and heavily-altered paragraphs are effectively an inventory written as prose.
- **Cautions specific to it:**
  - **The survey's dates run 5 to 30 years ahead of the assessor's, and the
    roll's 1900 is a placeholder.** Of the 60 parcels documented here, 23 carry
    a dated conflict. Where the two disagree the page shows the roll in the
    `Built …` tag and the survey's date as `building.completed`, with the
    conflict named in `unknowns`.
  - **Its printed ranges do not always match a parcel.** "800-04 22nd Street"
    spans two parcels (800–802 and 804–806) and both pages say so; "760-790
    Tennessee" spans three; "1103-05 Tennessee" and "1105-07 Tennessee" are the
    same building under two numbers in the same document, and only 1105–1107 is
    an address the city carries. Match on the printed address, record it as
    `address_as_surveyed`, and let a reader see both.
  - **It repeats the Central Waterfront statement's 118 22nd Street error** —
    the same author's footnote again gives the DPR 523B form for the dwelling
    at 718 22nd Street as "118 22nd Street", an address EAS has never had.
  - **It contradicts itself on the vacant lots**, listing "six vacant lots" and
    then naming seven, and on 740 Tennessee Street, which it says was
    constructed in 1881 and, four pages later, was moved to the site that year.
    Both readings are on the page.
  - **Two of the buildings it calls non-contributors predate the period of
    significance it gives.** 991 Tennessee (roll: 1933) and 1025 Tennessee
    (roll: 1937) are grouped with the 14 buildings it says were "constructed
    after the period of significance," which it defines as 1867–1945.
  - **Condominium conversion has taken out much of the best of it.** Fourteen
    of the addresses it names are now condominium APNs the roll gives 0 lot
    area, so AGENTS.md holds them back — including 920–922 Minnesota, half of
    the pair it names as a type example, and 1016–18 Tennessee.
  - **Business proprietors are named throughout** — the grocers, saloon-keepers
    and butchers of the 1890s to the 1940s, by name and address. Those are
    owners and occupants, so the pages carry the **firms** (Howley's Liquors,
    Dugan's Liquors, J. J. Twomey & Son's Market, Graham Fuel & Feed) and not
    the people. The architects, carpenters and contractors are kept.
  - Street renamings are given in passing, matching the Central Waterfront
    statement: Kentucky Street became Third Street, Sierra Street became 22nd
    Street, Butte Street became 19th, Solano Street became 18th, and Napa
    Street became 20th.
**The Duboce Triangle statement has no inventory table at all.** Like Central
SoMa, it is narrative from end to end: 130 pages of neighborhood history, a
chapter on property types and architectural styles, and a recommendations
chapter. The accompanying survey inventoried 552 properties and its
spreadsheet is not in the file, so the statement assigns no status code, rating
or per-property record to anything. What it does carry, and what the pages here
take, is a list of potential city landmark candidates, five proposed local
landmark districts with their member addresses printed out, and several dozen
buildings named in the narrative with a style, an estimated date and a reason
for the mention.
- **Cautions specific to it:**
  - **The candidate list is 38 entries and the text calls it 37.** "Presented
    below is a list of 37 potential city landmark candidates," the
    recommendations chapter says, and "Photographs of all 37 properties follow";
    the introduction says 38 twice. The bullets number 38. Every page that
    carries the candidacy says so.
  - **It contradicts itself on addresses more than most.** The Charles Strothoff
    House is 2274 15th Street in the narrative, 2272–2276 15th Street in the
    candidate list and 2272–2276 **16th** Street in the styles chapter; the
    apartment building at 221 Noe Street is 211 Noe in its figure caption; the
    1937 mixed-use building at 286–288 Noe Street is 266–268 Noe in its figure
    caption; 282 Castro Street is 282 **Church** Street in its figure caption;
    2168 15th Street is 2168 **18th** Street in its figure caption; the
    Norwegian-Danish Methodist church is 750 14th Street in the Scandinavian
    institution list and 754 14th Street in the narrative, and EAS has only 750.
    Follow EAS, record the printed form as `address_as_surveyed`, and name the
    disagreement.
  - **It contradicts itself on dates and on the Born tract's builder.** 963 14th
    Street is Ca. 1885 and Ca. 1880; 245 Castro Street is Ca. 1870 and Ca. 1875;
    101–111 Noe Street is Ca. 1890 and Ca. 1895; 106–112 Noe Street is 1924
    and 1922; 178–180 Church Street is a 1937 building and a 1911 building
    remodelled Ca. 1935; 3633–3635 16th Street is a 1940s building and a
    Victorian remodelled Ca. 1935; the St. Ansgar/Gethsemane merger is 1964 and
    1965; the Castro Street tract is Stephen A. Born's and William S. Born's.
    Both readings go on the page.
  - **Its "Ca." dates are estimates and the roll's 1900 is a placeholder**, so
    most of the disagreement between them is not a finding. The estimated date
    goes in `historic_survey.year_built_as_surveyed`, never in
    `building.completed`, which is reserved here for the dates the statement
    documents outright.
  - **Condominium conversion has taken out a quarter of what it names.**
    Twenty-eight of the parcels are now condominium APNs, which AGENTS.md holds
    back — including nine of the 38 landmark candidates. Ten of those
    twenty-eight are conversions since the last roll year their old APN appears
    in, so the APN EAS still carries has no 2025 roll row and the successor is a
    condominium.
  - **The Market Street frontage is deliberately outside its survey** — it was
    covered by the 2006–09 Market & Octavia survey — but the statement
    discusses those buildings anyway, so the Swedish American Hall, the José
    Theater and Safeway are all named without being inventoried.
  - **Business proprietors and building owners are named in passing**, as in the
    Dogpatch survey. Architects, builders and contractors are kept; residents
    and owners are not.
**The Eureka Valley statement has no appendix inventory either, and its
address-level findings are spread across four places.** Like Central SoMa and
Duboce Triangle it is narrative from end to end — 240 pages of neighbourhood
history, property types and styles, evaluation frameworks and recommendations —
with no property table and no status code assigned to any building. What it
carries at address level is:
- **The builder tables in the Streetcar Suburb chapter** (pp. 51–55), the best
  thing in it. Fernando Nelson's is a real inventory: ~50 rows of address, date,
  house form and style. Shorter runs follow for Charles L. Hinkel (5 houses),
  Louis Landler (11), John Anderson (2 rows covering 19 houses) and John A.
  Swenson (2).
- **The figure captions in the property-type and architectural-style chapters**
  (pp. 135–201), which are effectively a second inventory written as captions:
  roughly ninety buildings with a date, a form and a style.
- **The narrative chapters**, which name the churches, halls, banks, garages,
  schools, the library, the post office, the recreation centre, the breweries
  and bottling works, and — through long quotations from the 2015 citywide
  LGBTQ context statement — several dozen bars, shops and organisations.
- **The evaluation frameworks** (pp. 204–240), which name about twenty-five
  buildings as worked examples of what might be eligible under each criterion,
  and the **recommendations** (pp. 241–243), which put forward three potential
  San Francisco Landmarks — the Fernando Nelson House, the Kirby House and
  Phoenix Brewery, and the Charles Hinkel House — plus four concentrations of
  developer housing to study as potential historic districts.
- **Cautions:**
  - **Check a printed disagreement against the parcel before recording it as
    one.** This statement names buildings by whichever of a parcel's street
    numbers is to hand, and several apparent contradictions are nothing of the
    kind: Cliff's Variety is 471 Castro Street in the property-type chapter and
    479 in a footnote, and EAS puts 471, 479 and 483 on one parcel; the bank at
    Castro and Market is 410 in most passages, 400 and 400–410 in two captions,
    and 400 and 410 are one parcel. Collingwood Hall's 4144 and 4150 18th
    Street, and the Elephant Walk's 500 and 506 Castro Street, are the same
    again. Resolve both numbers before writing the disagreement down.
  - **The disagreements that survive that test cluster on its own landmarks.**
    The Castro Theater is 429 Castro Street in the landmark list and the style
    chapter and 429–431 in a caption, but the recommendations and an LGBTQ HCS
    quotation attach **Landmark #100 to 479 Castro Street** — a different parcel,
    and the one the statement itself identifies as the site of the Nasser
    Brothers' theatre of 1910, this theatre's predecessor, so the slip is
    between the two theatre sites rather than random. The Twin Peaks Tavern is
    401 Castro Street in the landmark list and **410** in an LGBTQ HCS
    quotation, 410 being the bank across the intersection. The Kirby/Phoenix
    Brewery building is 552 Noe Street in a caption and **560** in the
    industrial-production framework — two parcels — while the Kirby residence is
    560 in the narrative and **550** in a caption, a number EAS has never
    carried. Collingwood Hall is on 18th Street throughout and on **Collingwood
    Street** once. The Swedish-American Hall is 2168–2173 Market Street in the
    landmark list and **1274 Market Street** twice; the Women's Building is 3543
    18th Street once and **3548** twice, a different block. Nelson's Hartford
    Street row is 20–64 in the builder table and **2–64** in the
    recommendations. Record both readings and follow EAS.
  - **It contradicts itself on dates too.** Most Holy Redeemer is 1901 in the
    narrative and 1900 in the style chapter; the recreation centre is 1954 in a
    caption and 1956 in the text; 3951–3959 17th Street is 1910 with 28 units in
    one caption, 1910 with 20 units in the evaluation framework and ca. 1915 in
    another caption; 546 Liberty Street is 1897 in Nelson's table and ca. 1900 in
    a caption; 187 Douglass Street is ca. 1900 in one caption and ca. 1870 in
    another; 2500 Market Street is 1933 in the text and 1920 in a caption; the
    Hinkel house is 1892 in the builder table and 1891 in the recommendations,
    and Hinkel dies in 1908 in one passage and "sometime between 1900 and 1910"
    in another. The Castro group is 740–748 Castro, ca. 1892 in one caption and
    742–750 Castro, 1895/1898 in another.
  - **Its dates are reconnaissance-level and the statement says so twice** — it
    is "an evaluative tool, not a decision-making document," and inclusion or
    exclusion "does not represent a value judgement." Every page carrying a row
    from it says so.
  - **The roll's 1900 is a placeholder here as elsewhere**, so most of the gap
    between the statement's dates and the assessor's is not a finding. The
    statement's date goes in `historic_survey.year_built_as_surveyed` and is
    dropped where it simply matches the roll.
  - **Condominium conversion and stale APNs take out a tenth of what it names.**
    Twelve of the parcels are condominium APNs AGENTS.md holds back — including
    both halves of Nelson's 4141–4143 20th Street and his best house, the
    towered 4138 20th Street — and twenty more have no 2025 roll row, among them
    the Most Holy Redeemer neighbours at 150 Eureka Street, the earthquake
    cottages at 300 Cumberland Street and the Swedish-American Hall.
  - **Business proprietors, club presidents and bar owners are named
    throughout.** The firms are kept (Cora Lou Confectioners, Eggers & Company,
    the Phoenix Brewery, Ruby's Clay, Littleman's, McNaughton & Turner) and the
    proprietors are not. Architects, builders and contractors are kept, as are
    the public figures the historical record already covers — Harvey Milk, Bob
    Ross, Cleve Jones, Bobbi Campbell, Mayor P. H. McCarthy — and the civic-club
    leaders whose houses the statement names as their significance.
  - **It names addresses well outside the study area** as landmarks "related to
    Eureka Valley," as the earlier homes and first houses of its builders, and
    as citywide style examples. Those are documented as what they are, not as
    anything this statement surveyed.
**The Glen Park evaluation is a CEQA document, not a survey report, and that
changes the shape of everything in it.** Carey & Co. wrote it for the Glen Park
Community Plan EIR: a context statement of the neighborhood, a reconnaissance
survey of 110 parcels, an intensive survey of eight, a district analysis, an
impacts analysis and mitigation measures. It is 118 pages, of which roughly 30
are the context statement and 25 the property evaluations; the rest is
regulatory framework, prehistory, CEQA impact findings and the project
description. Where it carries address-level facts:
- **The "Description and Evaluation of Surveyed Properties" chapter**
  (pp. 44–60), the best thing in it — a full description, a documented
  construction date, an architect or builder from the building permits, an
  eligibility finding and an integrity assessment for each of seven properties
  on eight parcels: 584 Bosworth Street, 21 Brompton Avenue, 23–25 Brompton
  Avenue, 2830–2842 and 2852–2862 Diamond Street, the Glen Park BART station
  and its power station, and the Glen Park Elementary School. Five are found
  not eligible, the station eligible for the California Register only, and the
  school eligible for the National Register, the California Register and City
  Landmark designation.
- **A five-entry list in the impacts chapter** (p. 67) of the buildings the
  **San Francisco Planning Department** — not Carey & Co. — found eligible for
  the California Register in its own survey of the area west of Lippard Avenue
  and the NC district: 601 Bosworth Street, 657, 683 and 701–703 Chenery
  Street, and 2784–2786 Diamond Street. That survey, "Glen Park Area Plan HRE:
  West of Lippard and NCT" (SFPD 2010), holds the DPR forms and is a separate
  document.
- **The cultural-context and property-type chapters**, which name about
  thirty addresses as dated examples of a builder's cottages, a style or a
  building type, mostly in photograph captions.
- **Cautions:**
  - **Appendix C is a cover sheet.** The introduction says every one of the 110
    surveyed parcels was recorded on a DPR 523A form and the eight evaluated
    ones on 523B forms, "which are located in Appendix C." The appendix in the
    archived PDF is one title page and nothing else, so **no per-property DPR
    record, rating or status code can be taken from this document** — the
    reconnaissance survey of the other 102 parcels is effectively not in it.
    Appendices A-1 and A-2 are maps and Appendix B is the project description.
  - **It assigns no California Historical Resource Status Codes at all.** It
    lists the seven code headings in its regulatory chapter and then evaluates
    in prose. Pages carry the finding in `historic_survey.finding`, which is
    why that key exists; never translate a finding into a code.
  - **It contradicts itself on addresses, and the archived scan is annotated.**
    The Planning Department's eligible list prints "2784-2786 Chenery Street"
    for a Diamond Street parcel, and someone has written DIAMOND above it in
    ink on the archived copy. A photograph caption gives 701 Chenery Street as
    "107 Chenery Street"; the Spanish Eclectic commercial building at Chenery
    and Diamond is 664–670 in the text and 664–676 in both its captions, which
    is three parcels rather than two; 645 Bosworth Street is "645 Bosworth
    Avenue" four times and never "Street"; and 23–25 Brompton Avenue is
    "Brompton Street" twice.
  - **Its own counts do not always match.** The Craftsman row it prints as
    "763-791 Chenery Street" is "a row of five Craftsman homes" in the text and
    six parcels on the roll, all of them built 1921–1922.
  - **The city has since disagreed with its district finding.** The evaluation
    examined four concentrations, including the commercial core at Diamond and
    Chenery, and concluded that no eligible historic district exists in the
    plan area; Planning now carries seven of these parcels in the California
    Register-eligible **Glen Park Center Historic District** (period of
    significance 1897–1929). Planning also gives the BART station as
    individually listed on the National Register, which this evaluation found
    it not yet eligible for. Both disagreements are stated on the pages.
  - **Its dates are from building permits, not estimates**, so where they
    disagree with the roll the disagreement is real: 657 Chenery Street is 1872
    against the roll's 1900, 701–703 Chenery is "the early 1890s" against 1904,
    and 2852–2862 Diamond is 1925 against 1924. It also describes 21 Brompton
    Avenue as a three-story apartment building where the roll has a two-story
    single-family dwelling.
  - **It is dense with residents, and they are the bulk of its property
    histories.** Each of the five evaluated non-eligible properties gets a
    paragraph tracing owners and tenants through the census, city directories,
    voter registrations and the assessor's sales ledgers, by name and
    occupation, some of them still the owners. All of that is left out under
    the privacy rules. The **firms** are kept (the Mission Building Company,
    Van's Barber & Beauty Shop, Kerr's Toggery, the Glen Park Cleaners, Lucas'
    Hair Designing, the Glen Park Barber Shop, Derian Jewelers, the Enterprise
    Steam Beer Saloon, the G. H. Umbsden Realty Company), and so are the
    architects and builders (V. Teslo, Christopher J. Kernan, H. Barker, Lewis
    P. Hobart, Bliss & Fairweather, J. L. McLaughlin, Leo Epp, DeLuca and Sons,
    Ernest Born, Corlett & Spackman, Douglas Baylis, William G. Merchant, and
    the dairyman William Tietz who built his own house).
**The India Basin survey is the one document in this set whose own DPR 523
forms are in it**, and they are most of its value. It is 120 pages: 51 of
narrative, bibliography and recommendations, and the rest an appendix holding
38 Primary Records (523A), 13 Building, Structure and Object Records (523B) and
one District Record (523D) for a proposed boat-yard district. Where its
address-level facts are:
- **The 38 Primary Records** cover every building in the survey area built in
  or before 1962 — an APN, a street address, a construction date from the
  Department of Building Inspection, a resource-attribute code and a paragraph
  of physical description apiece. A Primary Record carries no status code and
  no eligibility finding, so most of these become a survey panel with a note
  and nothing else.
- **The 13 Building, Structure and Object Records** are the evaluated ones:
  a National Register status code (3S, 3CS, 6L, 6Y, 6Z), an architectural
  style, a builder, a construction history and a written eligibility finding.
  Four properties are found eligible — the Albion Brewery (881 Innes, National
  Register), and 900 Innes, 911 Innes, 967 Innes and 702 Earl Street for the
  California Register — and the rest are found ineligible, two of them with a
  note that they nevertheless warrant special consideration in local planning.
- **The District Record** proposes an India Basin Boat Yards district of eight
  parcels centred on Hudson Avenue and Griffith Street, eligible for the
  California Register under Criteria 1 and 3, period of significance 1893–1935.
  It describes each parcel's docks, ways, shops and sheds by APN, and it is the
  only place the report dates the boat-yard buildings.
- **The narrative chapters** name about a dozen more addresses — the school,
  the co-operative store, Anderson's own house and shop, the war-worker
  "junior fives" — of which most are numbers the city no longer carries.
- **Cautions:**
  - **The locational-data field (P2e) on a Primary Record is often the
    previous form's APN, copied down a run of adjacent properties.** 714, 718
    and 724 Innes all print Lot 003B; 939, 943 and 947 all print Lot 016B;
    1064 and 1068 both print Lot 007A. The form's own identifier field (P1) is
    the correct one in every case checked, and it is what the assessor's
    `property_location` agrees with. Take P1, not P2e.
  - **Two forms print the wrong block.** 951 and 955 Innes are given as Block
    3653; both are Block 4653.
  - **Its own counts do not match the appendix.** The methodology chapter says
    it prepared 523B forms "for twelve individual properties built before
    1939"; the appendix holds thirteen, all of them pre-1939. The report also
    gives the Hunters Point Restaurant a 1976 summary rating of 1 at 850 Innes
    while filing the restaurant's Primary Record under 840 Innes.
  - **EAS is the stale side here, not the survey.** 863 and 869 Innes Avenue
    resolve in EAS to Lots 014B and 014A, parcels the assessor has retired and
    the parcel dataset marks inactive; the survey's Lots 022 and 021 are the
    live ones and carry those addresses on the current roll. 714 Innes has an
    EAS row with no parcel number at all, and the survey's Lot 003 is what the
    roll puts the address on.
  - **It contradicts itself on the Hunters Point Restaurant, and on two
    dates.** The restaurant is 840 Innes Avenue in the property-type chapter
    and on its own form, and 850 Innes Avenue — Pop Anderson's house — in the
    1976-survey list and the condition chapter. 869 Innes is 2003 on its form
    and a 1938 "junior five" in the narrative; 967 Innes is 1917 on its form
    and in its building record and 1920 in the narrative; 963 Innes is the
    Wilmer and Hilda Wilson Residence on its form and "the Jorgensen cottage"
    in the narrative. Two of the building records date a house a year before
    its own Primary Record does (935 Innes: June 1934 against 1935; 993 Innes:
    November 1937 against 1938).
  - **Its addresses for the church do not agree either.** Our Lady of Lourdes
    at 410 Hawes Street is also identified as 955 Innes Avenue, which is a 1956
    dwelling on a different parcel across the avenue.
  - **The eight-parcel district it proposed is not the district the city now
    carries.** Planning maps the India Basin Scow Schooner Boatyard Vernacular
    Cultural Landscape over these parcels, California Register-eligible with a
    period of significance of 1875–1936, against the survey's 1893–1935. Both
    are on the pages.
  - **A large block of the waterfront has left the secured roll.** 702 Earl
    Street and 840 Innes Avenue, and four of the eight boat-yard parcels
    (4630/006, 4645/010, 010A and 011), are active parcels with EAS addresses
    whose APNs last appear on the 2023 roll, so the seeder makes no page for
    them — including the Heerdt boat yard at 702 Earl, one of the four
    properties the survey found individually eligible.
  - **The Building, Structure and Object Records are chains of title.** Each
    one traces owners and tenants by name through deeds, city directories and
    the census, often to the present owner, and the Primary Records print the
    current owner's name and address outright. All of that is left out under
    the privacy rules. The **builders** are kept (William J. Heerdt, Leo R.
    Miller, Konrad W. Richter, Arthur Simpson, Wilmer W. and Hilda A. Wilson,
    Ingeborg Jorgenson, Paul Runge, George M. Moore, James F. Gibbs and
    Katherine Stauffer), as are the shipwrights the repo already names —
    Johnson J. Dircks, William I. Stone, Henry P. "Pop" Anderson, Charles J.
    Jorgenson, Fred Siemer — the architects of the brewery's 1938
    reconstruction (Bakewell & Weihe), and the **firms** (Anderson &
    Cristofani, Allemand Brothers, Siemer & Bruer & Co., Wm. J. Heerdt Boat
    Building, Surfside Liquors, Nueva Castilla Iron Works, the Mountain Springs
    Water Company, R. F. J. Meiswinkel Co., Skyscraper Crane and Rigging Co.,
    Market Fellowship, the Hunters Point Co-operative Society).
  - Street renamings are given throughout and are worth keeping: Innes Avenue
    was 9th Avenue South and, for a decade from about 1880, Corea Avenue;
    Hudson was 8th Avenue South and Banama; Galvez was Trinidad; Griffith was
    'G' Street, Hawes 'H' Street, Lane 'L' Street; Evans was 5th Avenue South;
    Ingalls Street became Middle Point Road. The present names date from 1910.
**The Inner Mission North statement is short — 62 pages against the 118–261 of
the others read so far — and names far more addresses per page than any of
them, because its yield is almost entirely contributor lists rather than
individual write-ups.** There is no appendix inventory table of the usual
kind; instead Part 5, "Survey Findings," carries five proposed historic
districts and locally significant areas, each with its own contributory and
non-contributory building list printed as a comma-separated run of street
numbers, plus a short "properties of individual significance" list and a
"designated resources" list of buildings already landmarked. **453 distinct
numbered addresses are named**, counting a printed range by its low number:
the Guerrero Street Fire Line and Ramona Street National Register eligible
districts; the Hidalgo Terrace and South Van Ness Avenue–Shotwell–Folsom
Streets (SVN-S-F) California Register eligible districts; the Mission
Reconstruction District and Inner Mission Commercial Corridor (formerly the
"16th Street Commercial Corridor") locally significant areas; sixteen
properties of individual significance; eight designated resources (Tanforan
Cottages, the Mission Armory, the Sheet Metal Workers Hall, the Victoria
Theater, the Levi Strauss & Co. factory, the San Francisco Labor Temple, and
the Liberty Street Historic District); and the "Mission Historic
Entertainment theme," a short list of 16th Street and Mission Street theaters.
- **Cautions:**
  - **The document's own cover reads 2005; SF Planning's listing page reads
    2004.** The title page dates the survey "October 2001 – September 2005"
    and the PDF's own metadata title is "IMN Context 2005.doc," but the
    listing page files it as "Inner Mission North Historic Context Statement
    (2004)." Cited here as adopted 2004, per the listing page, with the
    cover's 2005 recorded alongside it.
  - **It is served from the same M-Files vault as the Dogpatch survey and the
    Glen Park evaluation, and the `SharedLinks.aspx` URL again returns an HTML
    shell.** Unlike those two, this document's REST content hash *is* its own
    `accesskey` — `…/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/ef5726f8f01317048294fa4befc3151c63c7d0f43ec4a26cbf5c21877a313274/content`
    — which is not something to assume from the other two documents' pattern;
    it was confirmed by fetching the `SharedLinks.aspx` page and reading the
    link its own markup embeds.
  - **The district lists are the survey's own boundary calls, not the city's
    Article 10/11 districts.** None of the five is currently a designated
    historic district; the survey proposes them as eligible or locally
    significant. Planning's own historic-resource-status data (`sf-planning`)
    independently flags many of the same parcels; where it does, the two
    agree without exception in what's been checked.
  - **An APN off the 2025 roll is usually a condominium conversion in
    progress, not a dead end.** Of the 43 addresses named here whose EAS
    parcel has no 2025 secured-roll row, 41 resolve to a live successor parcel
    via `sf-parcels` (`acdm-wktn`) rather than nothing at all, and 38 of those
    41 successors are themselves condominium or commercial-condo units —
    including 330 South Van Ness Avenue, whose retired APN last appears on the
    2021 roll as a tenancy-in-common building. Following the retired APN
    forward is what tells a genuine re-lotting (a live building parcel under a
    new number, as at 245 14th Street, 1834 15th Street, 80 Julian Avenue and
    87-89 Ramona Avenue, all four seeded here) apart from a condominium
    conversion, rather than treating "off the 2025 roll" as the end of the
    inquiry either way. AGENTS.md holds condominium unit parcels back the same
    as any other neighborhood's.
  - **The printed ranges are not always one parcel.** Twenty-one of the
    contributor-list entries print a range that spans more than one parcel on
    the block face (same-parity numbers only) — "3200-3214 17th St," for
    example, covers two. Each is documented on the parcel of its printed low
    number; the entry is not split into a page per parcel it happens to touch.
  - **376 Shotwell Street is 376-382 Shotwell Street four pages later.** The
    historical note on St. Charles School gives the single number; the
    individual-significance list gives the range. Both readings are on the
    page.
  - **The Louis Roesch Company plant the report names at 1886-1898 Mission
    Street, "to be demolished 2006," is gone.** EAS still carries the address
    on parcel 3547003, but no roll row exists for it on the 2025 secured roll
    at all — not even a condominium one — consistent with the report's own
    prediction and not documented here.
  - **Business proprietors are not named in this statement**, unlike the
    Dogpatch and India Basin surveys; nothing had to be withheld for that
    reason. The Thompson sisters who deeded Hidalgo Terrace to the city in
    1916 are named as subdividers of the land, not as residents or owners of
    any building documented here.
**The Inner Sunset statement has no appendix inventory table at all — the
narrative chapters are the whole of it, and they name addresses far more
densely than any other statement read so far.** Its "Architecture and
building types" chapter (pages 116–224 of 238) profiles builders and
architects one at a time and illustrates each with several of their houses,
so a single builder's profile can name a dozen addresses in a page or two.
Many entries are figure captions in a consistent shorthand — "1049 Irving
Street. Year built: 1894. Contractor: Henry Behrens." — which read directly
into a `historical_record` entry; the surrounding prose fills in style,
moves, and later use.
- **Cautions:**
  - **The rural-years chapters (pages 12–72) name very few street numbers.**
    Addressing hadn't reached the Inner Sunset yet for most of the period they
    cover; land is identified by cross streets and tract names, not numbers,
    and the few numbered addresses that do appear (early roadhouses,
    landowners' final home sites) mostly predate the buildings that stand on
    those parcels today. This chapter was read in full; its low yield is the
    expected shape, not a sign anything was skipped.
  - **A number sometimes gets two different construction dates from the same
    document.** 1225 Eighth Avenue is dated 1900 in the "surviving nineteenth
    century houses" chapter and 1903 in builder Alphonso Harrington's own
    profile. Both readings are recorded, per AGENTS.md.
  - **A printed range can span two EAS parcels that are genuinely two
    buildings, not a clerical range.** 320–326 Judah Street is one landmark
    building (Article 10, "DOELGER BUILDING") split across parcels 1763020
    and 1763021 with identical assessor figures; documented once, at 320,
    the parcel that already had a page. 1352–1360 Irving Street is different:
    the statement's own text ties both halves to one 1926 building by
    architect Samuel Heiman flanking the since-demolished Irving Theater, and
    EAS confirms two live parcels (1340/1342/1360 and 1352/1356, the latter
    sharing frontage with 1288 Fifteenth Avenue) — both are documented, since
    both are real, standing buildings.
  - **Only architects, builders, contractors and named firms are recorded
    here** — no first owners, residents or occupants, including where the
    statement names one as a building's architect *and* its first occupant
    (Charles J. Colley at 1329–1331 Ninth Avenue); only the architect role is
    kept.
**The OMI statement is short — 64 pages, no appendix inventory table, and a
narrative built around four distinct sub-neighborhoods (Ocean View, Ingleside,
Ingleside Terraces, Merced Heights) rather than one continuous history.**
Its addresses come almost entirely from figure captions illustrating each
neighborhood's property types — "Ocean View residential: 222 Plymouth Avenue,
built 1904" — plus a handful of addresses named in the narrative text
(the Ingleside Racetrack land sale, the Geneva car barn, earthquake-cottage
examples). This is the low end of the density range for the series: about
0.6 addresses per page, against the Inner Sunset's ~1.5.
- **Cautions:**
  - **The four sub-neighborhoods split across two different DataSF analysis
    neighborhoods, and Ingleside Terraces is its own EAS category.** Ocean
    View, Ingleside and Merced Heights addresses all resolve to
    `nhood='Oceanview/Merced/Ingleside'`; Ingleside Terraces addresses
    (Cedro, Moncada, Borica, Cerritos, Victoria, and the upper 1500–1900
    block of Ocean Avenue) resolve to `nhood='West of Twin Peaks'` instead,
    a category shared with several unrelated neighborhoods. Following the
    root AGENTS.md precedent that split Corbett Heights out of Castro/Upper
    Market, Ingleside Terraces got its own neighborhood directory
    (`san-francisco/ingleside-terraces/`) rather than folding into a future
    catch-all `west-of-twin-peaks/` directory; the rest filed under a new
    `san-francisco/oceanview-merced-ingleside/`, matching the EAS category
    name.
  - **A photo caption's street name doesn't always match EAS's.** "302 Jules
    Street" (a figure caption) is EAS's Jules *Avenue*; the parcel spans
    300–302, and is documented at 300 with the printed form kept as
    `address_as_surveyed`.
  - **Two dates for the same building, in the same document.** 1345 Ocean
    Avenue (Ingleside Presbyterian Church) is dated 1921 in the narrative
    text and 1923 in a photo caption of the same building; the assessor
    separately dates it 1909. All three readings are recorded rather than
    picking one. 215 Randolph Street is dated "circa 1878" here against the
    assessor's 1907, and 301 De Montfort Avenue (St. Emydius Catholic
    Church) is dated 1928 here against the assessor's 1939 — both are
    recorded as disagreements, not resolved.
  - **One printed address has no EAS record at all**: 5 Plymouth Avenue, a
    mixed-use building at the corner of Sagamore Street and San Jose Avenue.
    EAS carries only 1 and 3 Plymouth Avenue nearby, neither with a parcel
    number, and no record at 5. Stays undocumented.
  - **One parcel's governing APN is retired.** 501–505 Faxon Avenue (the
    Robinson Apartments) resolves in EAS to block/lot 6934009, which was
    dropped from the assessor's map in 2002; the current roll carries the
    same building, still addressed 501/505 Faxon, under 6934029 — the
    parcel `sf-parcels` returns for that point, fronting 202–206 De Montfort
    Avenue on the block's other side. Documented under 6934029 at 501 Faxon,
    per DATA-SOURCES.md's guidance to follow the assessor's own
    `property_location` when a retired APN and a spatial join disagree.
  - **One address named in the document is not in the OMI district at all.**
    A footnote locates Jose de Jesus Noe's ranch house — a building that
    predates and has nothing to do with the OMI subject area — at "today's
    55 Woodward Street," a Noe Valley/Mission-area address well outside the
    Subject Area's boundaries. Left as a candidate for whichever
    neighborhood's pass covers Woodward Street, not this one.
  - **Only architects, developers and named firms are recorded** — no
    residents, owners or occupants, per AGENTS.md's privacy rules. This
    includes the two African-American families named in the demographic
    chapters as early Merced Heights homeowners; neither is named on any
    page.
**The Market & Octavia statement is the first in this set whose best yield is a
pair of appendix tables built from city directories, and the first whose
appendix build years are not its own research.** It is 136 pages: an
introduction defining a plan area that crosses nine neighbourhoods, a chapter on
the surveys that came before, a 60-page chronological history, a property-type
chapter, a bibliography, and five appendices. There is no per-property survey
table of the usual kind — the Market & Octavia Historic Resources Survey, some
1,500 DPR 523 forms, is a separate document this statement was written to
accompany and is not in the file. Where its address-level facts are:
- **Appendix A** lists the 98 residential buildings standing in the Industrial
  Employment Study Area from the reconstruction of 1906–1909: block, lot, street
  number, street, year built.
- **Appendix D** lists all 148 industrial buildings standing in that study area,
  with block, lot, address, year built, and — the real find — the occupant of
  each in the **1936 telephone directory** and the **1953 city directory**.
  Appendices B, C and E are period subsets of D and add nothing but a few
  disagreeing years.
- **The narrative chapters** name about 90 numbered addresses with a date, an
  architect, a designation or a use: the landmarks and the previously surveyed
  buildings in chapter III, the Gilded Age builders' work, the Scandinavian and
  union halls, the post-quake institutions, and the property-type chapter, whose
  figure captions are effectively a small illustrated inventory.
- **Table 2** (p. 92) is a directory of the unions and labour agencies in the
  study area in 1953, by address — eleven more addresses, and the only place the
  Building Trades Temple's seventeen tenant locals are listed.
- **Cautions:**
  - **The appendices' build years are the Assessor's Office data the survey
    worked from in 2006–07, not dates it researched** — its own footnotes say
    so. Where they agree with the current roll they add nothing, and where they
    differ the difference is a revision by the same office, not a second
    opinion. Pages carry the appendix year as `year_built_as_surveyed` only when
    it differs from the 2025 roll, with a note saying where it came from.
  - **The report contradicts itself about which building is where.** 54 Waller
    Street is Fire Department Engine House No. 19 on p. 63 and the First Baptist
    Church in the caption on p. 111; the Swedish-American Hall is 2174 Market
    Street on p. 46 and 2168 Market Street on p. 64; the Building Trades Temple
    is at 200 Guerrero Street, at Fourteenth and Guerrero, and at Fourteenth and
    Valencia in three passages; the Recorder Building is 1935 in the text and
    1934 in a caption; Carpenters Hall is 112 Valencia Street in Table 2 and
    "the former site of Carpenter's Hall" at 100 Valencia Street in Appendix D.
    Its own appendices disagree on five buildings' years (1450 Howard, 3384 16th,
    165 Grove, 30 Otis, 1340 Mission), and the narrative disagrees with the
    appendix on four more (the Lick Baths, the Levi Strauss factory, the
    Coca-Cola warehouse and the Bekins Warehouse). All of these are on the
    pages as stated disagreements.
  - **Follow the appendix's block and lot, not its printed address.** Nine
    findings resolve only that way: 3 Pearl Street is the parcel the assessor
    addresses 1815–1819 Market, 74 Otis is 86 Otis, 145 10th is 147 10th, 40
    Lafayette is 99 South Van Ness, 1760 Mission is 1764 Mission, 1661 Market is
    1663 Market, 40 Woodward is 44 Woodward, and 67 Haight has an EAS row with
    no parcel number at all. **The printed address can also lead to the wrong
    building**: EAS carries 224 Guerrero Street with no parcel number and its
    coordinates fall in the parcel next door, a 1916 building Planning codes C;
    the Sheet Metal Workers' Hall is the parcel beside it, which the assessor
    addresses 224 Guerrero, the roll dates 1906 and Planning flags as an Article
    10 landmark.
  - **Condominium conversion has taken out most of the Mission Dolores blocks it
    inventories.** 31 of the addresses are condominium parcels AGENTS.md holds
    back — the whole Pearl Street and Elgin Park run, seven of the Clinton Park
    contributors, and the Church, Dolores and 16th Street rows the statement
    counted as post-quake reconstruction.
  - **The directory columns name proprietors as well as firms**, in the usual
    "Surname Initials trade" form. The firms are kept and the proprietors are
    not: Murasky W. F., E. Percival Wetzel, Barney H. Barnard, H. Hartzell,
    George Katz, H. L. Auger, Henry E. Lapkin, Lawrence DeLong, E. A. Bailing,
    Norbert I. Epping, John H. Shaw and E. P. Fisher are all in the source and
    on no page. The architects, builders and contractors are kept — including
    Leonard Mosias, an architect listed at 1488 Howard Street in 1953, and
    Alfred S. Gough, a contractor and builder at 10 Washburn Street in 1936.
  - **The columns also carry the compiler's own annotations**, which are not
    occupants: `nl` (not listed), cross-references to a neighbouring number
    ("#165-67", "(155-57)", "(1445= Wuelker Infra Red Ltg"), and one "yrblt
    1971". Those are dropped; "vacant" and "residence" are kept, because they
    are what the directory found.
  - **A page can already belong to another survey.** 25 of the parcels here were
    documented from the Inner Mission North statement, whose panel occupies the
    one `historic_survey` slot the page contract gives; on those, this survey's
    identity findings ride the timeline as a 2007 entry instead. Those pages
    also had their `district`/`status` keys renamed to the renderer's
    `eligible_district`/`finding`, which is what the earlier pass meant and what
    keeps `data.json` and `index.html` round-tripping.
  - **The James Lick Baths is filed under another street.** The statement, the
    assessor and Planning all address City Landmark No. 246 as 165 Tenth Street;
    EAS puts more addresses for that parcel on Grace Street, so the page the
    site already had for it is 66 Grace Street, with 165 10th Street as an
    alias.
  - **Its bibliography cites Page & Turnbull's other reports by address** — 361-65
    Brannan, 425 and 650 First, 869 Folsom, 333 and 350 Fremont, 178 and 388
    Townsend, 35 Stanford, 465 Tenth, 100 First Plaza. None is a property in the
    plan area and none was pursued.
**The Mission Dolores statement is the shortest in this set and the one whose
address-level yield is most concentrated in a single chapter.** It is 104 pages
— methodology, an 80-page history running from Ohlone ethnography to Mission
Action Plan 2020, a property-type chapter, and Part IV, "Survey Findings". It
has no appendix inventory table. What it carries at address level is:
- **Part IV's four lists** (p. 82): 31 addresses reprinted from the 1968 Junior
  League *Here Today* survey; 7 properties listed in or formally determined
  eligible for the National Register and the California Register; 8 San
  Francisco landmarks with their numbers; and the names of six existing
  historic districts in the neighbourhood.
- **The Department's own eligibility finding** (p. 89): 18 properties found
  individually eligible for the National Register and the California Register
  under Criterion C/3 (Architecture), possibly also under Criterion A/1 for
  their association with post-1906 reconstruction.
- **Three sites put forward for further landmark evaluation** (pp. 94–95):
  St. Nicholas Cathedral (2005 15th Street), St. Matthew's Church (3281 16th
  Street) and Congregation Sha'ar Zahav (290 Dolores Street), each with a
  character-defining-features paragraph drawn from a Planning DPR Primary
  Record of 2002, 2003 or 2007.
- **The property-type chapter's figure captions** (pp. 75–81), a small
  illustrated inventory of type examples — single-family residences, flats,
  Romeo flats, apartment buildings, mixed-use and single-story commercial
  buildings, schools and churches.
- **The narrative chapters**, which name the churches, the schools, the Levi
  Strauss factory, the buildings that survived 1906 west of Dolores Street, and
  the one commercial building, one apartment building, one 1942 duplex and one
  1940–41 apartment building it counts as the whole of the survey area's new
  construction in those years.
- **Cautions:**
  - **Two of the *Here Today* rows print a 15th Street number the street has
    never reached.** "3639-3641 15th Street" and "3650-3652 15th Street" sit
    between 2047 15th Street and 3656 17th Street in a list otherwise sorted by
    street then number; EAS carries no 15th Street address above 3500, and both
    numbers exist on several of the neighbourhood's other numbered streets.
    Neither was resolved, and guessing which street was meant is exactly the
    stretch AGENTS.md forbids.
  - **It contradicts itself on four buildings.** St. Matthew's Church is 3281
    16th Street in the recommendations and 3321 16th Street in a figure caption
    — two parcels a block apart, and the second is on the Mission Dolores
    block. The Holy Family Day Home is 229 Dolores Street in the survey
    findings and 299 Dolores Street in the bibliography — two parcels on the
    same block, and only 299 is the one Planning names. St. Nicholas Cathedral
    is constructed in 1904 in the recommendations and in 1919 in the chapter on
    modern development. Mission High School is a two-phased construction of
    1925 and 1927 in one passage and 1926 in another. All are on the pages as
    stated disagreements.
  - **A printed disagreement is often two numbers on one parcel.** The Second
    Church of Christ, Scientist is 651 Dolores Street in the recommendations and
    655 in a caption; the Women's Building is 3543 18th Street in the National
    Register list and 3541-3543 in the landmark list. Both pairs are single
    parcels, so neither is a finding. Resolve both numbers before writing a
    disagreement down.
  - **Four buildings are named on a street other than the one their parcel is
    addressed on.** 3703 and 3697 17th Street are 500–512 and 505–507 Church
    Street to the assessor; 3750 18th Street is 440 Dolores Street; 450 Church
    Street is 325 Sanchez Street; 3250 18th Street is 376–382 Shotwell Street;
    3689 19th Street is 601 Dolores Street. Each page is titled on the
    assessor's street and records the statement's number as
    `address_as_surveyed`.
  - **The district summaries and map are not in the adopted file.** Part IV
    defines two eligible districts — Chula-Abbey Early Residential and Alert
    Alley Early Residential — and says "a map and district summaries are
    attached". Pages 83 and 91 are blank and carry no image, and Appendix I,
    the archeological zones the property-type chapter says is attached, is
    absent too. So **the statement names no district contributors.** Planning's
    own boundary dataset (`sf-historic-districts`) does carry both districts,
    plus a third — Chula-Dolores-17th Fire Survivors and Reconstruction — that
    the adopted statement never names, and the Chula-Abbey district is now
    listed under Article 10. District membership on a page comes from that
    dataset, not from this document.
  - **Its survey materials are drafts and the state declined them.** The DPR
    forms Carey & Co. prepared were never accepted by the California Office of
    Historic Preservation, which in 2013 decided not to enter the 2010 survey
    findings in the State Historic Resources Inventory. The 2022 eligibility
    findings are the Planning Department's own, made on review of those
    materials. Every page carrying the eligibility finding says so.
  - **Condominium conversion takes out a sixth of what it names**, and the
    conversions are recent enough that the parcel EAS still carries is often the
    retired one: 154 Dolores Street, 200 Dolores Street, 718 Church Street, 93
    Cumberland Street (with 651–655 Dolores) and 48 Landers Street all resolve
    to a retired APN whose live successors are condominium units. 216 Dorland
    Street, 96 Cumberland Street, 83–85 and 38–44 Sharon Street, 574–576 Church
    Street, 3663–3665 17th Street and 229 Dolores Street are condominium units
    outright. Between them they take out five of the 18 individually eligible
    properties and the Second Church of Christ, Scientist.
  - **The 1968 rows can describe a building that is gone.** 542–546 Church
    Street is in the *Here Today* list; the assessor dates the 21-unit apartment
    building on that parcel to 1975.
  - **It is dense with people and most of them are not the building's.** The
    history chapters read census returns and voter registers block by block and
    describe households by occupation, and the Latino, LGBTQ and labour chapters
    name residents and congregants. The **firms and institutions** are kept
    (Levi Strauss, the Leonard Lumber Company, Mission Marble Works, the Dairy
    Delivery Company, the Columbia Park Boys Club, Congregation Sha'ar Zahav,
    the Mission Turn Verein), as are the **architects and builders** (John Reid,
    Jr., Charles I. Havens, Theodore Lenzen, Willis Polk, Frank T. Shea, John O.
    Loftquist, Harry S. Weiss, William H. Crim, Francis W. Reid), the patron
    Virginia Fair Vanderbilt, and the public figures the historical record
    already covers — Alexander Berkman, whose year at 569 Dolores Street the
    statement documents outright.
- **Citation label:** name the consultant(s), the report and its adoption
  date, and link the SF Planning listing page.

**The Van Ness Auto Row survey is the most densely addressed document in this
set**, and the only one so far that hands over an assessor block *and lot* for
every building it evaluates.

- **Shape of the yield.** Three parts, all of them usable:
  - **Section IV, pp. 67–70** — the evaluation tables: **112 buildings**, each
    with a printed address, a block/lot, a date built, a property type and a
    California Register status code, grouped by the code (`1S`+`3CS`, `3CS`+
    `5D3`, `3CB`, `3CD`, `3CS`, `6Z`, `7`). The status code is in the group
    heading, not the row, so a row parsed on its own loses it.
  - **Section V, p. 71** — 44 more auto-related buildings identified but not
    evaluated, with year built, architect or builder, and a terse reason.
  - **Sections II–III, pp. 11–66** — the narrative, which is where the
    architects, first tenants, garage capacities, building names and the
    demolished buildings are. Roughly 90 numbered addresses beyond the tables.
- **Cautions:**
  - **`pdftotext -layout` gets 97 of the 112 evaluation rows on a two-space
    column split.** The other 15 print the address and the block/lot separated
    by one space (`1350 Van Ness/1465 Bush 670/16, 19`); match on the block/lot
    pattern instead. Four rows of Section V run the architect column into the
    notes the same way and need transcribing by hand.
  - **A row's address is sometimes two frontages** (`730 Polk St./771 Ellis`).
    Put the second in `extra.address_note_as_recorded` and let the resolver
    compare them.
  - **The survey abbreviates the high end of a range** — `1523-25 Franklin`,
    `1243-5 Van Ness`. Spell it out before handing it to the resolver, or the
    range expands downwards.
  - **The report disagrees with itself on three addresses**, all recorded as
    conflicts rather than reconciled: the Hub Garage is 1663–1667 Market Street
    in the table and 1661–1667 in the text; the Marine View Garage is
    2020–2034 Van Ness Avenue in the table and 2020 in the text; and the
    narrative puts an electrical servicing company at 930–980 Van Ness Avenue,
    a number the avenue does not carry, where the tables have 928 and 950.
  - **Fourteen of its build dates disagree with the assessor's roll**, most of
    them because the block was redeveloped after 2010 — 1000 Van Ness Avenue
    (survey 1920–21, roll 1998), 550–590 Van Ness (1908–09 / 1999), 1335 Larkin
    (1913–14 / 2022), 500 Turk (1935 / 2022) and so on. The survey calls these
    buildings extant; it was written in 2010. Record both, adjudicate neither.
  - **Its assessor blocks are right except one:** 1725 Sacramento Street is
    printed `641/1A` and resolves to parcel 0643001A.
  - **People.** The survey is built on city directories and is thick with
    proprietors — the machinists and repairmen who opened shops, the dealers
    whose names are on the showrooms. Kept: the **firms** (Chanslor and Lyon,
    Goodyear, Firestone, Michelin, the Electric Storage Battery Company, Kahn
    and Keville, the Middleton Motor Car Company, the Pioneer and National
    Automobile Companies), the **architects and builders** (Bernard Maybeck,
    Willis Polk and Company, John Galen Howard, Weeks and Day, Ernest Coxhead,
    Sylvain Schnaittacher, the O'Brien Brothers, MacDonald and Applegarth,
    MacDonald and Kahn, George Applegarth, Frederick H. Meyer, Herman Barth,
    Cunningham and Politeo, John E. Dinwiddie, T. Paterson Ross, Arthur S.
    Bugbee, A. Lacy Worswick, William Knowles, James R. Miller, Ward and
    Blohme, John H. Powers, W. L. Schmolle, S. Heiman, Hladik and Thayer, and
    the builders Joseph Pasqualetti and William Helbing), and the two dealers
    the city's own landmarks are named for. Dropped: every individual
    proprietor of a repair shop, machine shop or specialty trade.
- **Citation label:** `William Kostura, Van Ness Auto Row Support Structures: A
  Survey of Automobile-Related Buildings along the Van Ness Avenue Corridor,
  prepared for the San Francisco Department of City Planning, adopted 2010`.

**The Carnegie branch libraries nomination is the clearest case in this set of
a document about buildings that never names their addresses.** Forty-three
pages on the seven San Francisco Carnegie branches: the grant programme, the
politics, the architecture, the architects, the property type, the defining
features, a photographic appendix and a reprint of Bertram's "Notes on the
Erection of Library Buildings". The branches are named by neighbourhood, dated
and credited — Richmond 1914 (Bliss & Faville), Mission 1915–16, Sunset 1918,
North Beach/Chinatown 1921 and Presidio 1921 (all G. Albert Lansburgh), Noe
Valley 1916 (John Reid, Jr.), Golden Gate Valley 1918 (Ernest Coxhead) — and
located only by street name in figure captions or by cross street. **Not one
street number for any of the seven.** The two numbered addresses in the whole
document are other work by one of its architects. Anyone tempted to fill the
gap from outside should read "The evidence bar" first; the branch addresses are
resolvable from the Article 10 landmark index (DataSF `97yj-54sx`), which is a
different source and should be registered as one.

- **Citation label:** `Tim Kelley, Origins of the Seven San Francisco Carnegie
  Branch Libraries 1901-1921 — context statement for the landmark nomination of
  the Carnegie branch libraries, San Francisco Planning Department, January
  2001`.

**The North Beach statement is the densest document in this set after Central
SoMa**, and the only one whose yield is split about evenly between a reprinted
inventory, three architect appendices and a narrative that dates buildings in
its figure captions.

- **Where the addresses are.** Five places, and a run that reads only the
  narrative gets about a fifth of them:
  - **Appendix B, printed pp. B1–B7** — the 1982 North Beach Survey's listed
    resources: **210 rows**, each an address, an assessor block and lot, and a
    district or individual listing. This is the structured core. Seven of the
    rows are objects in Washington Square rather than buildings.
  - **Appendix A, printed pp. A1–A33** — twelve reconstruction-era architects,
    almost all Italian or Swiss-Italian, each sketch ending in a list of
    buildings **with construction years**. About 90 dated attributions.
  - **Appendix C, printed pp. C1–C2** — a clean table of modern architects,
    address, year and property type. 39 rows.
  - **Chapter X, printed pp. 188–190** — the landmark, National Register,
    California landmark, *Here Today* (1968) and Legacy Business lists, all
    address-keyed, several with founding years for the businesses.
  - **Chapter XI, printed pp. 191–192** — the 2019 updated survey's 44
    individually eligible resources, with what each is.
  - **The narrative, pp. 6–186** — construction dates and architects in figure
    captions, the 1913 and 1949 Sanborn readings (stables, photography studios,
    club rooms, theatres), the speakeasies, and the schools and churches.
- **Cautions:**
  - **Chapter X's designation lists give numbers and no dates.** The first
    pass dated all seventeen rows to the statement, 2018, and fifteen reached
    pages that way; they were re-dated on 2026-09-18 from the NPS index, DataSF
    `97yj-54sx` and the Office of Historic Preservation's register. One
    National Register number is misprinted: the North Beach Branch Library is
    `10000501` here and `11000501` in the NPS index. See LESSONS.md.
  - **Appendix B's designation cells are the row as it stands today, not in
    1982.** Beside the survey's district or listing, nine rows name a city
    landmark or National Register number, and six of those designations
    postdate the survey: Landmarks 226 (1999), 228 (2001), 237 (2002) and 287
    (2019), and National Register 07001469 (2008) and 100006073 (2021). Their
    clauses were removed from the 1982 findings and entries on 2026-09-18;
    Landmarks 5 (1968), 33 (1970), 127 (1981) and 129 (1981) predate the
    survey and stay. The Landmark #287 cell is also on the wrong row: it is
    printed against 544–58 Union (0103/011), and the register puts No. 287 at
    524 Union (0103009).
  - **`pdftotext -layout` handles Appendix B on a two-space column split**, but
    four rows wrap: `700 Filbert St./1811-21 Powell St./700 Columbus Ave./4-12
    Via Bufano` and `651-73 Union St./1656 Powell St./585 Columbus` continue on
    the next line, and two designation cells do the same. Transcribe those four
    by hand.
  - **The survey abbreviates the high end of a range** — `530-50 Chestnut`,
    `1453-59 Grant`, `465-67 Broadway`. Spell it out before the resolver, or
    the range expands downwards.
  - **An abbreviated range usually has one number EAS never gave a parcel.**
    `545-55 Green`, `1628-30 Grant`, `1445-49 Grant`, `1859-67 Powell`, `55-59
    Osgood` and `843-845 Filbert` all read as split across two parcels, and in
    every one of them the odd number out carries no `parcel_number` in EAS and
    was placed by its coordinate point onto the lot next door. Where the numbers
    that *state* a parcel agree, the record is on one lot and the split is the
    point-placement caution firing. The assessor's `property_location` is the
    tie-breaker: it reads `1630 1628 GRANT AV`, `1449 1445 GRANT AV` and `0845
    0843 FILBERT ST` — the recorded range, on one parcel.
  - **`ptn` after a lot means the resource is a portion of that lot** — and
    since 1982 that portion has often become a lot of its own with a *different*
    number, so `ptn` names the 1982 lot, not today's parcel. `545-55 Green St.,
    0131/019 ptn` is the worked example: lot 0131019 today is 460-468 Columbus
    Avenue, an office building of 1936, while the Green Street frontage is
    0131020, of 1908. Keep the value in `assessor_lot_as_recorded`, but treat it
    as a check on the *block*, not as the parcel. A hyphenated run of lots
    (`0088/049-051`, `0115/066-069`) names no single parcel at all, and those are
    the rows whose ranges really have been split across parcels.
  - **Streets with no type in EAS.** Broadway and Via Bufano carry no
    `street_type`, which is what `scripts/seed_pages.py`'s `build_inventory`
    crashed on until this pass. `Bob Kaufman Place` is `BOB KAUFMAN ALY`,
    `Medau St.`/`Medau Place` is `MEDAU PL`, `Cadell Alley` is `CADELL PL`,
    `Nobles Alley` is `NOBLES ALY`, and `Adler Place`/`William Saroyan Place`
    is **`SAROYAN PL`**, which has exactly one address record in EAS.
  - **The document disagrees with itself constantly** — 18 conflicts recorded,
    not one of them reconciled. The pattern is a figure caption against the
    body: 555 Francisco is 1923 in Appendix A and 1928 in the caption and the
    property-type chapter; the Dante Building and the Italian Athletic Club
    have their captions apparently swapped (1927/1935 against 1935/1927, with
    the halls chapter giving 1936); St Francis of Assisi is 610 Vallejo in the
    landmark list and 620 in the property-type chapter; the Francisco school is
    2170 Powell in one chapter, 2190 in another, and 330 Francisco Street dated
    1931 in one and 1939 in the other; Saints Peter and Paul is credited to
    Fantoni in one appendix and Porporato in another.
  - **The city's analysis neighborhood splits the survey area.** North Beach as
    this document draws it runs across four of the city's own neighborhoods:
    251 of the pages this pass wrote are `north-beach`, 68 `chinatown`
    (everything around Grant, Stockton and lower Columbus, including City
    Lights, Fugazi Hall and the Bank of Italy building), 25 `russian-hill`, and
    one each in `nob-hill`, `marina` and `financial-district`. That is the
    city's boundary, not this project's judgement, and `resolve_eas.py
    --area-from-nhood` — added in this pass — is what files them that way.
  - **People.** The architect sketches are biographies: they give each man's
    own house, his family's addresses and his office. **Kept:** the design
    attributions, the contractors and building companies (DeMartini Building
    Company, Devincenzi Brothers & Company, Cuneo and Costa, C.N.P. Ahlgren,
    Kidd & Anderson), the firms a building was put up for, and the historical
    figures the city's own survey names as the reason a building is
    significant — John F. Fugazi commissioning Fugazi Hall, Abe Ruef
    commissioning the Hildebrand Stables, A. P. Giannini and Andrea Sbarboro at
    the two bank buildings, Ferlinghetti and Peter D. Martin founding City
    Lights, the artists whose studio 521–23 Francisco was built as. **Dropped:**
    every residence, including the architects' own homes, Allen Ginsberg's
    apartment at 1010 Montgomery, Lawrence Ferlinghetti's flat at 333–43
    Chestnut, the labour leader's cottage at 115 Telegraph Boulevard, and the
    home address of the man shot in 1932. Where the *only* stated significance
    of a building is that someone lived there, the finding records the
    building's eligibility and leaves the residency out.
- **Citation label:** `Michael R. Corbett, with a 2019 updated survey and
  evaluation by Katherine T. Petrin and Shayne E. Watson, North Beach, San
  Francisco Historic Context Statement, prepared for the Northeast San
  Francisco Conservancy, 31 January 2018 (revised 8 October 2020), adopted
  2022`. Page source id `north-beach-context-statement`; the PDF is a plain
  fetch from
  `https://sfplanning.s3.amazonaws.com/default/files/Preservation/hcs_north_beach.pdf`.

**The Japantown statement is the clearest case in this set of a document whose
whole yield is in its prose and its picture captions.** 112 pages, no appendix
inventory: the appendix is nine pages of Ben Pease's copyrighted Japantown maps
(PDF pages 95–103), images with no text layer and not ours to redistribute.

- **Where the addresses are.** Three places, and a run that reads only the
  history chapters gets about two-thirds of them:
  - **The narrative chapters, printed pp. 10–70** — the Western Addition's
    Victorian development, the Jewish congregations, the African American and
    Filipino communities, Nihonmachi's commercial and institutional life,
    internment, resettlement, and the A-1 and A-2 redevelopment areas. Churches,
    schools, halls, hostels, shops, hotels, associations and newspapers, each
    normally with a year.
  - **The Property Types chapter, printed pp. 71–92** — every figure caption
    names a street number *and* a style ("An Italianate style single-family
    house at 1807 Octavia Street"), and each property-type section ends by
    listing what in the survey area is designated or has been found eligible.
    This is the closest thing the document has to an inventory, and it is
    entirely in captions.
  - **The footnotes** — three addresses appear nowhere else: the Knights of
    Dimas-Alang at 1717 Sutter Street, the Japantown Art & Media Workshop's
    first home at 1852 Sutter Street, and the Hokubei Mainichi building's 2008
    demolition at 1746 Post Street.
- **It contradicts itself four times, and every one is about an address.** State
  them; do not pick. Congregation Ohabai Shalom's synagogue is 1831 Bush Street
  from the 1890s Sanborn maps and the 1895 temple is 1881 Bush Street. The
  national JACL headquarters is 1765 Sutter Street in one chapter and the site
  of 1761–65 Post Street in another. The Japanese Cultural and Community Center
  of Northern California is secured at 1840 Sutter Street, sited at 1858 Sutter
  Street and footnoted at 1852 Sutter Street. And the Fillmore Auditorium
  building is 1912 in the property-type chapter and 1910 — as Majestic Hall — in
  the history. A fifth, in a footnote, is a plain slip: the Kokoro Assisted
  Living data sheet is cited as "1881 Post Street" for the building the text
  puts at 1881 Bush Street.
- **Half the addresses it names no longer exist**, which is the substance of the
  document rather than a defect in it: the A-1 and A-2 clearances and the Geary
  Expressway took the numbers with the buildings. 1500, 1516, 1609, 1661, 1690,
  1705 and 1760 Post Street, 1617 Gough Street, 1623 Webster Street, 1698, 1717,
  1823, 1826, 1858 and 1898 Sutter Street, 1433 Divisadero Street, 1540 Ellis
  Street, 1440 and 1620 O'Farrell Street, 1534 and 1669 Geary, 1612 and 1859
  Fillmore Street and 1901, 1905 and 1919 Bush Street have no EAS record at all.
  Expect a run on this statement to leave a third of its findings unresolved and
  to be right to.
- **Two addresses appear only as households** — 1812 Bush Street and 1628 Post
  Street — and one landmark report names the family who lived at 2066 Pine
  Street. None were extracted. The privacy limits bite here as hard as anywhere
  in the register: this is a document about a community, and most of its people
  are residents.
- **A footnote number welds itself to the next caption.** `pdftotext -layout`
  renders "…reestablish the California Cleaners.<sup>136</sup> *Pine Street
  Laundry, 1946.*" as "California Cleaners.136 Pine Street Laundry, 1946", which
  scans as an address at "136 Pine Street". There is no such finding. Check any
  hit whose number is far outside the block range around it.
- **The consultants' own office is on the title page** — 724 Pine Street, Page &
  Turnbull. The advertiser trap in AGENTS.md, in its simplest form.
- **The neighborhood directory needs `--area-from-nhood`.** The site had two
  pages under `japantown/` when this run started, so proximity scattered the
  corridor into `tenderloin` and `presidio-heights` — 1975 Post Street came back
  as Presidio Heights. With the flag the city's own analysis neighborhoods
  decide: 34 pages Pacific Heights, 12 Japantown, 4 Western Addition, 1 Presidio
  Heights. Note that the Japantown analysis neighborhood is much smaller than the
  statement's study area, so most of the yield files under `pacific-heights/`.
- **Eight construction dates disagree with the assessor**, all recorded and none
  adjudicated: 2006 and 2031 Bush, 1848 and 1881 Pine, 1530 Buchanan, 1691
  Laguna, 1801 Octavia and 1940–1946 Fillmore. Five of the eight are the roll's
  1900 placeholder against a real year in the document.
- **Citation label:** `Donna Graves and Page & Turnbull, Inc., San Francisco
  Japantown Historic Context Statement, prepared for the San Francisco Planning
  Department as part of the Japantown Better Neighborhood Plan, May 2009 final
  draft; SF Planning lists it as revised 2011`. Page source id
  `japantown-context-statement`; cite the `SharedLinks.aspx` URL and fetch the
  REST content path.

**The Russian Hill statement is the smallest study area in this set and one of
the densest.** 60 pages covering the block bounded by Greenwich, Lombard, Larkin
and Polk plus three buildings at the northwest corner of Lombard and Larkin — 30
properties, 35 buildings. There is no appendix inventory table; the facts are in
the narrative, the figure captions, the footnotes, the architect biographies and
a twenty-one-page appendix of resident biographies.

- **Its Larkin Street numbers were changed, and the report prints both.** This
  is the only statement read so far that carries a renumbering inside its own
  study area, and it is the trap that would cost a run the most. The appendix
  heads each profile with the historical number and adds "site of today's
  #N" — 2507 → 2525, 2509 → 2525, 2513 → 2537-2539, 2517 → 2555, 2519 → 2555
  and 2565, 2612 Polk → 2650, 2614 Polk → 2652. **Every one of those historical
  numbers is a live address in EAS today, on a different parcel**, so the
  resolver placed six of them on a neighbour's page until they were repointed at
  the number the report itself gives. The give-away was 2509 Larkin landing on
  the parcel of the extant 1888 house next door. Read the appendix's "site of"
  parentheses before running the tool, not after.
- **The same printed number can be two buildings.** 2515 Larkin Street is the
  1888 Stick-Eastlake house that still stands *and*, before the renumbering, the
  1882 cottage on the site of today's 2543-2545. The report prints the second as
  "2515 Lombard" once and "2515 Larkin" twice.
- **The OCR is the worst in this set.** "Hil" for Hill, "Kostua" for Kostura,
  "l2l2 Lombard" for 1212, "100 I Front Street" for 1001, "1205 Filbert2061
  Hyde" for two addresses run together, "80s and Quandt" and "Dos and Quandt"
  for Boss and Quandt. A mechanical scan of the text misses several addresses
  entirely for that reason. Take a number only where it reads cleanly or a
  second mention confirms it.
- **It contradicts itself on addresses five times**, all recorded on the pages'
  `unknowns` and none adjudicated: the 1926 house is 2505-2507 Larkin twice and
  2507 Larkin three times; the 1904-1905 flats are 1257-1259 Lombard three times
  and 1257-1261 twice, and 1261 is the separate 1876 house behind them; the 1908
  flats are 1263-1267 Lombard three times and 1263-1267 *Larkin* once, and the
  appendix numbers them 1257-1259 as well; 1208 Lombard is "1208 Larkin" in
  footnote 11; and the buyer of the 2614 Polk house is at 1233 Lombard on p. 18
  and 1271-1275 Lombard everywhere else.
- **The second seam is the architect biographies, pp. 33-38.** Seven architects,
  and their profiles name about thirty numbered buildings elsewhere in the city
  with a date apiece — Meussdorffer's Pacific Heights apartment houses, Ross's
  Islam Temple and West Side Christian Church, Righetti's hotels, Young's
  Francesca Club and Hotel Californian. That seam yielded 37 findings against 52
  from the study area itself, and it is the reason this run touched eight
  neighborhood directories rather than one. **Expect the same shape from the
  other Kostura statements.**
- **Appendix I is entirely residents** and is why the yield is not larger. It
  carries real building facts — construction dates, alterations, demolitions,
  the "site of today's" mapping — and they were taken; the biographies were not.
  Two exceptions were published under the root AGENTS.md's allowance for notable
  past residents already covered by published sources: Gelett Burgess at
  1210-1212 Lombard Street and Alice Eastwood at 1241 Lombard Street.
- **Ten resolved findings could not become pages**, and eight of them are the
  same thing: the parcel carries no row on the assessor's secured roll at all,
  which the seeder requires. They are the large apartment houses — 945 and 947
  Green, 2555 Larkin, 2500 Steiner, 2000 and 2006 Washington, 1925 Gough — and
  the report says why: several are the 1910s-1920s "cooperative" apartment
  buildings, whose parcel is not assessed as one property. The ninth and tenth
  are 2652 Polk Street, whose own parcel is retired and whose EAS point falls in
  the parcel next door.
- **Nineteen construction dates disagree with the assessor**, all recorded in
  `building.completed_conflict` and none adjudicated. Most are the roll's 1900
  placeholder against a real year in the document.
- **Citation label:** `William Kostura, The West Slope of Russian Hill: A
  Historical Context and Inventory of Historic Resources for Residential
  Buildings around Lombard and Larkin Streets, prepared for the Russian Hill
  Historic Resources Inventory Committee of the Northeast San Francisco
  Conservancy, 2006, revised 2009; SF Planning lists it as the Russian Hill
  Historic Context Statement, adopted 2009`. Page source id
  `russian-hill-context-statement`; cite the `SharedLinks.aspx` URL and fetch
  the REST content path.

**The Parkside statement is a narrative history with a list stapled to the
back, and the list is nearly the whole yield.** 58 pages, no appendix inventory
table, no APN printed anywhere, and the address-level material is concentrated
in three plain lists on a single page.

- **Page 50, "Other Structures of Interest", is the batch.** Three lists —
  *Parkside Cottages* (59 numbers, all of them 1908 Parkside Realty Company
  cottages), *Other Residential* (65 numbers from an informal 2007 walking
  survey of houses predating the stucco Sunset row house) and
  *Commercial/Civic/Religious* (11). That is 135 of the 160 findings. The other
  25 come from the six Notable Buildings write-ups (pp. 44–49), the photograph
  captions and the footnotes — and those are the *better* findings, because
  they carry architects, contractors and firm dates where the lists carry only
  a number.
- **House numbers on the numbered avenues are hyphenated to the street name.**
  "2476-20th Avenue" is 2476 20th Avenue. It is the Western Neighborhoods
  Project's house style and it appears in every caption and every narrative
  mention. A range-aware reader parses it as a range and a plain
  address-regex misses it entirely, which is why a first pass over this file
  finds eleven addresses in a document that has a hundred and sixty. *Read the
  lists; don't regex the prose.*
- **The lettered street names are historical and are never addresses.** The
  Sunset and Parkside streets were known by initial letters (T Street for
  Taraval, U for Ulloa, W for Wawona, H for Lincoln Way) until the Parkside
  Realty Company petitioned for full names, and the statement deliberately uses
  the letter name whenever it writes about a pre-1909 event. No number in this
  report needs a 1909 conversion — the district had almost nothing built before
  1905 and its numbering arrived with its names — but a reader who takes "20th
  Avenue and T Street" for an address has misread the convention, not found one.
- **The cottage list is 59 numbers and the text says 62 were built and 61 still
  stand.** The report calls the list "complete" and it is not; nothing
  reconciles the three counts. Take the 59 that are printed and leave the
  arithmetic alone.
- **The Other Residential list is the weakest material in the document** and
  says so itself: an informal walking survey, expressly "not intended as a
  comprehensive survey", with the only dating being "most" are Craftsman
  buildings put up "before 1925". Four of its numbers have no EAS record at all
  — 2532 22nd Avenue, 2454 and 2458 28th Avenue, 2499 30th Avenue — and three
  of those sit one or two off a number that does exist. *That near-miss is the
  trap: 2454 and 2458 are a digit away from a real 2456, and nothing in the
  record chooses.* Leave them unresolved.
- **Assessor years disagree with the statement constantly, and it is the 1908
  cottages that do it.** 49 of the 147 published findings carry a
  `building.completed_conflict`; 41 of those are cottages the report dates to
  1908 against roll years scattered from 1906 to 1916. The roll is dating the
  raised-and-remodelled building, the report is dating the original cottage.
  Record both; the conflict is the honest state.
- **800 Taraval Street is in the report's Parkside and the city's West of Twin
  Peaks.** Its parcel is a corner lot the assessor addresses as 2399 18th
  Avenue and files under West of Twin Peaks. `--area-from-nhood` put the page
  there, which is right: the district a consultant drew is not a neighborhood
  directory. Expect one or two of these from any statement whose study area is
  a named district rather than an analysis neighborhood.
- **Four addresses appear in this report only as somebody's home** — Parkside
  District Improvement Club officers, named with their houses in the narrative.
  Not recorded, per the root AGENTS.md. Two of those houses are also on the
  1908 cottage list and one carries a dated photograph caption; the building
  facts were taken and the residents were not.
- **A second entry from the same source on the same page is a duplicate, not a
  finding.** Four addresses appear both in a p. 50 list and in a caption or a
  Notable Buildings write-up. The caption always says more — a firm year, a
  builder, a style — so the list entry was declined rather than published
  alongside it. *Check for this before publishing any statement that carries
  both an inventory and a narrative: the generic entry lands next to the
  specific one on the same timeline, at the same date, saying less.*
- **Citation label:** `Richard Brandi and Woody LaBounty, Western
  Neighborhoods Project, San Francisco's Parkside District: 1905–1957 — A
  Historical Context Statement, produced for the Mayor's Office of Economic and
  Workforce Development, March 2008, adopted 2008`. Page source id
  `parkside-context-statement`; the S3 URL is both the citation and the fetch.

**The Oceanside statement is 28 pages, two columns, and its endnotes are the
best part of it.** A Kostura statement, so it behaves like the Inner Sunset and
Russian Hill ones: narrative history, no appendix inventory, and the addresses
scattered through the prose rather than tabulated.

- **`pdftotext -layout` interleaves the two columns line by line** and makes the
  file unreadable and un-greppable — "the Nels Hagerup Residence at 1218-24 46th
  out during the middle of the 19th century, the Avenue." Extract each page one
  column at a time (`-x 0 -W 308` then `-x 300 -W 312` on a 612pt page) before
  reading. Five of the document's addresses are invisible to a regex over the
  interleaved text, including two of its best.
- **Four of the findings come from the endnotes**, which is a higher share than
  any other statement in this set: the Stick-Eastlake cottage moved onto 1575
  48th Avenue in 1924, the two restored Harrington houses at 1231 and 1255 42nd
  Avenue, and the Oceanside Riding Club at 1370 48th Avenue that gives the
  neighbourhood's name its last recorded use. *Read the notes section of a
  Kostura statement as material, not as apparatus.*
- **Note 45 contradicts the sentence it is attached to.** The text calls the
  Lodge at 1300-1304 La Playa demolished; its own footnote says the building was
  converted to apartments, doubled in size before 1929, and still stands. Stated
  on the page's `unknowns`, unadjudicated.
- **Half the buildings this report calls extant have numbers EAS no longer
  carries.** 1315 48th Avenue ("extant—converted to a dwelling"), 4131 Kirkham
  ("extant but heavily remodeled") and 1534 Great Highway ("extant but heavily
  remodeled") all come back with no EAS record, and in each case the neighbouring
  numbers are one or two off. Conversion and rebuilding along the Great Highway
  and the outer avenues has renumbered these lots; the report's number is the
  historical one. *Do not reach for the neighbour.*
- **The block-face rows are real facts with no address.** The fifteen Craftsman
  houses Alonzo Harrington built on the 1200 block of 42nd Avenue in 1911-13,
  Lincoln U. Grant's eighteen on the 1200 block of 37th Avenue in 1912-13, the
  row of six on the 1200 block of 41st Avenue and the row of five on the 1600
  block of the Great Highway are each given as a block, never as numbers. Kept
  as unresolved findings rather than dropped, because a later run with a Sanborn
  or a permit run could place them.
- **The survey this statement accompanies is not in this file.** Kelley &
  VerPlanck produced 511 DPR 523 A forms, 60 B forms and 5 district forms for
  the Oceanside between 2008 and 2010. None of them are here. That is a separate
  corpus and a good lead.
- **The lettered street names are historical**, exactly as in the Parkside
  statement: H Street is Lincoln Way, I is Irving, J Judah, K Kirkham, L Lawton,
  M Moraga, N Noriega, O Ortega, P Pacheco. The 1909 renaming is described in
  the document itself at p. 11.
- **Citation label:** `William Kostura, with Kelley & VerPlanck, Historic
  Context Statement of the Oceanside: A Neighborhood of the Sunset District, San
  Francisco, commissioned by SPEAK (Sunset Parkside Education and Action
  Committee), May 2007, updated March 2010; SF Planning lists it as adopted
  2012`. Page source id `oceanside-context-statement`; cite the
  `SharedLinks.aspx` URL and fetch the REST content path.


**The Transit Center District survey is 95 pages and its inventory is all in
the back.** A Kelley & VerPlanck report, so it behaves like the Bayview-Hunters
Point and India Basin ones: a narrative history, and then the addresses in
tables. Four places carry them, and the citation locator should say which.

- **The four tables, and what each gives.** Appendix Table 1, *Existing Survey
  Ratings within Study Area*, is the long one — 170 rows, each with the
  assessor's block as a row header and the lot per row, the address (often as a
  **range**: "20-8 2nd Street", "601-5 Market Street"), a building name, and up
  to six earlier ratings: the 1976 citywide survey, the Heritage *Splendid
  Survivors* letter, the Article 10 landmark number, the Article 11 category,
  whether it is listed in the National Register, and a status code. It gives no
  construction dates. The DPR 523 D district record carries two more —
  86 contributors and 33 non-contributors — with address, APN, construction
  date, property type and status codes. Appendix Table 2 lists the 24
  individually significant properties outside the district in the same shape.
  The narrative adds architects, alterations and events the tables never
  mention.
- **The rating columns can be read by vocabulary, not by position.** The column
  positions shift from page to page and `pdftotext -layout` will not hold them,
  but the six rating vocabularies barely overlap: a 1976 rating is a bare digit
  0-5, a Heritage rating a letter A-D, an Article 10 entry reads "No. 144", an
  Article 11 category is a Roman numeral, National Register listing is "Y" or
  "Y-D", and a status code looks like 3S or 6Y2. Classifying each token by which
  vocabulary it belongs to parsed 170 rows with one token left over.
- **An asterisk on a 1976 rating** means the building was not in the Planning
  Department's historic resource database when KVP checked, "most" of them, the
  report says, through demolition or lot merger. Worth carrying onto the page.
- **The survey is a redevelopment-area survey, and it says so.** It lists
  thirteen active projects that would demolish buildings it had just recorded,
  and several of those projects were built. Check the assessor's year built on
  every parcel before publishing a construction date: where the roll year is
  later than 2008, the building the survey described is not the one standing.
  Three parcels here are in that state (645 Howard Street, 652 Mission Street,
  350 Mission Street); the honest treatment is to state both years and let the
  page's `unknowns` carry the disagreement, never to assert a demolition the
  report does not record.
- **It contradicts itself often, and mostly about addresses.** The Marine
  Electric Company Building is 195-97 Fremont Street in the narrative and
  342-56 Howard Street in the tables; the Crellin Estate Building is 585 Howard
  Street in the narrative and 583 in the table; the Aronson Building is 700
  Mission Street in the narrative and 86 3rd Street in the table; the Rialto is
  100 New Montgomery Street in the table and 116 in the narrative; the Pacific
  Telephone & Telegraph Building is 134-40 New Montgomery Street and 1925
  everywhere except one passage that says 130 and 1924. Its table also marks
  the Folger Coffee warehouse at 200 Spear Street demolished while its narrative
  calls it standing, and dates the Veronica Building to 1907 in the table and
  1947 in one narrative sentence. Every one of these is a `conflict` on the
  finding, and none of them is ours to settle.
- **Its survey area overlaps the Central SoMa survey area**, which this repo
  read in August 2026. 57 of the 123 pages this pass reached already carried the
  Central SoMa `historic_survey` panel, and a handful already carried the same
  narrative facts. The renderer holds one survey panel per page, so on those
  pages this survey's ratings could not be shown at all and only the fact the
  other survey does not carry — that the building contributes to the proposed
  New Montgomery, Mission & Second Historic District — went onto the page, as a
  dated listing entry on the timeline.
- **Hunt Street has no EAS record**, so the Hemphill Building at 15 Hunt Street
  cannot become a page. Nor can 83 Stevenson Street, 177 and 183 and 195 Fremont
  Street, 200 Spear Street, 525 and 676 Howard Street, 666 Folsom Street, 201
  Main Street or 693 Mission Street — the addresses this part of downtown lost
  to the Transbay project, Foundry Square and the towers of the 2010s.
- **Two parcels here are open questions for a person**, filed as issue #163:
  the Paramount at 680 Mission Street, whose parcel's lowest EAS number is the
  page of the parcel next door, and 678 Mission Street, which
  `scripts/render-backlog.txt` grandfathers because the renderer crashes on it.
  The survey's facts for that second one are recorded and declined, not lost.
- **Citation label:** `Kelley & VerPlanck Historical Resources Consulting,
  Transit Center District Survey, San Francisco, California — Final, prepared
  for the San Francisco Planning Department, July 22, 2008, adopted 2012`. Page
  source id `transit-center-district-survey`; the S3 URL is both the citation
  and the fetch.


**The Showplace Square survey is two documents, not one, and the second is
where the yield is.** SF Planning publishes six files under
`default.sfplanning.org/Preservation/showplace_survey/`: Kelley & VerPlanck's
130-page context statement of 22 October 2009, a 34-page **survey data table**
the department itself compiled in May 2011, two DPR 523 D district records, and
two one-page keys. The statement's own conclusion says KVP surveyed 547
parcels; the 2011 data table carries **633 rows on 607 parcels**, so it is the
later and wider record, and it is the one to read first.

- **The data table is an Excel print, and `pdftotext -layout` cannot recover
  its rows.** Cells are wrapped and staggered across baselines: a row's
  assessor parcel number often sits on a different visual line from its
  address, and a note can start a line above its own row. Every layout-text
  parse tried here mixed adjacent buildings' architects, styles and dates. What
  works is the PDF **content stream**: each table row begins with a `Td` that
  returns the pen to the address column's x (52.14 in this file), so splitting
  on those and assigning each drawn string to a column by the x it lands at
  reconstructs the table exactly. Two independent parses agreed on 633 rows
  and the content-stream one was right in all 167 disagreements.
- **The 2009 statement's five appendix tables are a second inventory**, on
  pages 116–130, and they carry what the data table does not: prior survey
  ratings (Table 1, 79 rows — *Here Today*, the 1976 citywide survey, Heritage,
  Article 10, the UMB survey, National Register status), structural type and
  architect (Table 2, 28 rows with DPR 523 B forms; Table 5, 158 rows needing
  further work), and the historic occupant of every district contributor
  (Table 3, 98 rows) and non-contributor (Table 4, 40 rows). The counts the
  statement's own conclusion gives — 16 and 82 district contributors, 28
  B-forms, 158 for further work — match the parse row for row, which is the
  cheapest check available on a table extraction.
- **The appendix tables are rotated Word tables and each row is one `BT…ET`
  block**, so their rows read cleanly in stream order even where their
  baselines interleave. Reading them by y alone puts one row's occupant on its
  neighbour.
- **The two halves disagree, and the disagreement is the page's to carry.**
  37 parcels get one construction date from the data table and another from the
  appendix; 19 more are contradicted by the data table's own note. 498 Alabama
  Street is 1941 in the table, 1910 in the appendix, and the note explains
  both — a 1910 timber warehouse rebuilt in concrete in 1941. Status codes
  disagree too: the appendix gives 498 Alabama 3CD, the table 6L.
- **The note column is the richest field in the table and needs sorting before
  use.** 349 rows carry a substantive note; about 245 of those name the firm
  ("Golden Gate Meat co.", "Superior Blanket and curtain Cleaning Works") or
  the use ("brass foundry", "egg and butter warehouse"), and the rest are the
  surveyor's judgement ("Intact small-scale industrial building with finely
  executed brick cornice"), a cross-reference ("See APN 3531013") or an
  administrative aside. A name filter that only looks for firm suffixes takes
  all three; the leading word is the tell, and an adjective at the head of the
  note means it is a description, not a name.
- **The note also carries dated events nothing else records** — 94 of them:
  additions, rehabilitations, National Register listings, a demolition. They
  are separate timeline facts, not part of the construction entry.
- **Kansas Street north of 16th is Henry Adams Street today**, and the
  statement writes it both ways ("2 Kansas (Henry Adams) Street", "101 Henry
  Adams (Kansas) Street"). EAS holds only HENRY ADAMS, so the Kansas form does
  not resolve — a rename with the numbers carried over, like Lexington and
  Dupont.
- **The survey area is the city's Mission Bay analysis neighborhood as much as
  Potrero Hill.** 69 of its parcels come back Mission Bay from the assessor and
  EAS, which is a directory this site did not have; Showplace Square is the
  vernacular name for the same blocks and the neighborhood hub says so.
- **Two rows share one parcel more often than in other statements** — 17 APNs
  carry more than one data-table row, and the appendix repeats a parcel across
  tables. Joining the two inventories on the APN alone attaches one row's
  architect to its neighbour; join on the street number too, and fall back to
  the APN only where each side has exactly one row for it.
- **Citation label:** `Kelley & VerPlanck Historical Resources Consulting and
  the San Francisco Planning Department, Showplace Square / Northeast Mission
  Historic Resource Survey, context statement dated October 22, 2009, survey
  data dated May 2011, adopted 2011`. Page source id `showplace-square-survey`;
  pages cite the SF Planning landing page, which links all six files, and each
  finding's locator names the file and page it came from.

**The South of Market statement carries no appendix inventory at all, and its
address-level material is denser than any statement in this set except North
Beach and Central SoMa.** Like Duboce Triangle and Eureka Valley it is
narrative from end to end — historic context chapters, an architects and
builders chapter, and a property-types chapter — but unlike those, almost
every one of its worked examples cites a specific street number, because the
118 pages cover a district Page & Turnbull surveyed intensively (1,128
properties) rather than reconnaissance-level. 188 candidate numbered-address
mentions were found by a regex sweep; 155 became findings after discarding
intersections with no number, undated mentions with nothing else to check,
and addresses outside the South of Market Area named only as an architect's
other work.

- **The real inventory is a separate, uncollected document.** The
  recommendations chapter says outright that "Industrial properties that
  appear individually eligible…are identified in the attached DPR 523 B forms
  prepared by Page & Turnbull as part of the South of Market Area Plan
  Survey" — three times, for residential, industrial and commercial
  properties alike. That survey (1,128 DPR 523A primary records, 165 523B
  forms, 4 523D district forms) is not bound into this PDF and was not found
  on the SF Planning site during this pass. It is the same shape as issue
  #115's Market & Octavia survey and would be a substantially larger yield
  than the statement itself — a good acquire-pass lead, not attempted this
  run.
- **The architects-and-builders chapter is the richest single section in this
  set.** Six architects and builders (Frederick H. Meyer, the O'Brien
  Brothers, George Wagner, Joseph A. Pasqualetti, James H. Hjul, H.C. Baumann)
  each get a named-building list with a date apiece — 40-plus addresses from
  one chapter. Cross-reference against the property-types chapter before
  treating two mentions as independent: several of these same buildings
  reappear there as type examples.
- **The statement contradicts itself on street numbers more than most in this
  set, and Holy Trinity Greek Orthodox Church is the worst of it.** The same
  building (built 1903, destroyed 1906, rebuilt and rededicated 1909, now St.
  Michael's Ukrainian Orthodox Church) is given as "335 7th Street," "345 7th
  Street" and "735 7th Street" in three different passages. Recorded as one
  finding under the fullest passage (735, with the rebuilding cost and
  rededication date), with the other two forms named in `conflict` — treating
  three descriptions of one dedication as three separate buildings would have
  been the wrong kind of thoroughness.
- **George Wagner's own list disagrees with the architects-and-builders
  narrative on one date.** 1019-1021 Mission Street is "the garage…(1915)" in
  the 1914-1919 architects section and "1019-1021 Mission Street (1922)" in
  Wagner's own later list. Both dates are on the finding as a stated
  `conflict`, not adjudicated.
- **A person can be named twice for the same building without it being a
  duplicate.** 938 Howard Street is credited to the O'Brien Brothers as
  architect in one chapter and to developer Louis R. Lurie in another — both
  are the same 1922 building, not two facts to publish separately. Merged
  into one finding with both people in `extra`.
- **Read in one session, resolved in another, and the gap nearly cost the
  whole read.** The 2026-08-25 pass read all 118 pages and wrote all 155
  findings, then hit a session network policy that blocked `data.sfgov.org`
  outright, so nothing could be resolved and PR #161 was closed unmerged with
  the findings stranded on an abandoned branch. They were recovered from that
  branch a week later and published. **A read whose resolve step cannot run is
  still worth committing — but land it on `main`, not on a branch that gets
  closed**, or the next session has no way to know the reading was already
  paid for. Check `data.sfgov.org` is reachable before starting a run; it costs
  one `curl` and it is the thing that decides whether a run can finish.
- **The renumbering guard refuses this statement's whole reconstruction era,
  and the assessor settles it.** A 2009 survey writes 2009's street numbers
  about buildings put up in 1906–09, so the guard — which exempts only records
  that print their own block and lot — declined 47 findings. Comparing each
  one's date to the assessor's `year_property_built` for the parcel the join
  chose separated them cleanly: 22 agreed within three years (most exactly:
  1907 on a parcel the assessor dates 1907) and were resolved by hand, and the
  rest disagreed by 10 to 124 years and stayed unresolved — 620 Folsom Street's
  1854 Parrott mansion sits on a parcel built in 1922, which is exactly the
  error the guard exists to catch. The guard now prints that comparison in its
  refusal note, so the next run is handed the check instead of computing it.
  **Mark a hand resolution `by_hand`** or the next `apply` recomputes it away.
- **Citation label:** `Kelley & VerPlanck Historical Resources Consulting,
  prepared for Page & Turnbull, Inc., South of Market Area Historic Context
  Statement, FINAL, June 30, 2009; SF Planning lists it as adopted 2011`. Page
  source id `south-of-market-hcs`; the S3 URL is both the citation and the
  fetch — a plain fetch, no vault shell.

## The South of Market survey table

The per-property record the 2009 South of Market statement cites as
"attached". It was never on the current sfplanning.org site; the archived
Planning site (`sfgov.org/sfplanningarchive`, frozen February 2019) still
lists every survey file, and they all fetch plainly.

- **What is on the page.** The results table twice (sorted by address and by
  block-lot — the same 2,140 rows), a Key to its two ratings, the state
  status-code sheet, a findings map, an FAQ, and six DPR 523D district
  records: South Park (47 pp.), South End Historic District Addition (10),
  Bluxome and Townsend (10), 6th Street Lodginghouse (2), and the Western
  SoMa Light Industrial and Residential district (124, with its 721-property
  list). The individual 523A/B forms are only behind the interactive map.
- **What a row gives.** APN, a low and high street number, street, year built
  as surveyed, a California status code, the district (only where the parcel
  is inside one), an integrity rating 0–7, an architecture rating 1–5 (the
  Key: 4 and 5 may be individually eligible, 30 buildings rated 5), a notes
  column that is mostly the historic building or firm name, and the plan area.
- **How it was published.** A `historic_survey` panel headed "South of
  Market Historic Resource Survey (2011)": the code and its meaning, the
  district (`eligible_district` for a contributor code, `existing_district`
  otherwise), integrity as "N of 7", the architecture rating in `note`, the
  name in `entries`, and `year_built_as_surveyed` where it differs from the
  roll. Four notes credit an architect (Mario Ciampi, Frederick H. Meyer,
  Sutton & Weeks, Weeks & Day), carried as `architect_as_surveyed`. The
  notes column's descriptive sentences were not published — they are the
  survey's wording, and a panel has no row for them.
- **Cautions.**
  - **Read it from the word boxes, and give wrapped cells to the row
    below.** The export bottom-aligns its cells; see LESSONS.md.
  - **Most rows are boilerplate.** 644 are under fifty years old or vacant,
    with a 6Z note and no ratings; they are counted, not written as findings.
  - **The survey is fifteen years old, and SoMa has rebuilt since.** 24
    resolved rows sit on parcels the 2025 roll dates 2008 or later with a
    different year — the rated building is very likely gone (including the
    National Register-listed row at 260 10th Street). They are declined, not
    published as demolitions.
  - **A 3D row can print no district.** 726 Natoma is one; the table is
    taken as printed.
  - **The Central SoMa survey (2016) re-rated part of this area.** 184 of the
    pages it reached already had the Central SoMa panel; the two panels sit
    side by side, and their codes disagree in places (630 Brannan: 7R here,
    3CD there). Neither is adjudicated.
- **Citation label:** `South of Market Area Historic Resource Survey, 2011`;
  page source id `soma-historic-resource-survey`.

## The South of Market survey's district records

Five DPR 523D records on the same archived Planning page as the results table,
plain fetches under `https://default.sfplanning.org/GIS/SouthSoMa/Docs/` (the
dossier long said six; the page links five). Read whole on 2026-10-25 as
`soma-district-records`, 223 PDF pages.

- **What each gives.** Sixth Street Lodginghouse (5 pp.) is a contributor list
  by block/lot with each hotel's 1914-directory name. Bluxome and Townsend (21),
  the South End Addition (26) and South Park (47) narrate their contributors one
  by one — designer, builder, client, first and long-running business occupants
  — and close with architect biographies that name other works by street number
  and year. Western SoMa (124) carries a 721-row element table, then lists of
  hotels, flats, Romeo flats and designers by address, and biographies.
- **Page source ids**, one per record: `sixth-street-lodginghouse-hd-1997`,
  `bluxome-townsend-hd-2009`, `south-end-hd-addition-2009`,
  `south-park-hd-2009`, `western-soma-hd-2010`.
- **How it was published.** Historic names to `building.former_name`; credits to
  `building.architect`/`builder`/`developer`; site history to
  `building.site_before`/`former_address`; dated construction, occupancy and
  sales to the timeline; a survey year that disagrees with the roll by more than
  two years to `building.completed_conflict`.
- **Cautions.**
  - **Most of the designer lists were already on the pages.** The South of
    Market context statement reprints these records' architect lists and
    biographies almost word for word, and it was published first. 57 of 190
    resolved findings were duplicates; what survived is the builders, the
    developers, the occupants and the names the statement left out. Run
    `--overlap` before writing a single description.
  - **Western SoMa's element table is the results table.** Same APNs, codes,
    ratings and notes as `soma-survey`; it was compared, not re-extracted.
  - **The Sixth Street list's block/lot can contradict its number.** 96 Sixth
    (Hotel Esmond) is printed on 3704/025, across the street from where 96
    falls; it stays unresolved. The transcription also drops letters ("Hotel
    Henr .") and adds glyphs ("Hötel"); a name one letter off the page's own
    (Alton/Alden) was declined rather than guessed.
  - **The designer lists outlive their buildings.** Six credits landed on
    parcels the roll dates 1985–2023. `check.py --overlap` now flags these
    before seeding (`(not seeded yet)`); this run seeded three such pages and
    had to delete them.
  - **People.** The South End and South Park records name residents from city
    directories (1933–1982) and owners from chain-of-title research down to
    2008. None was taken. Taken: designers and builders, developers documented
    as historical figures (Robert McMillan, the Bothin Real Estate Co.), and
    1914 lodginghouse names even where the name is the keeper's.
- **Citation label:** the record's own author, title and date, as each page
  source's `name` gives it.

## Verification log

One entry per pass, oldest first. Each says what was read, what it yielded in
counts, and what it taught — the last of those is the part that matters to the
next run.

- **Verified:** 2026-08-11 (read all 197 pages; 159 inventory rows plus ~60
  numbered-address mentions in the narrative, resolving to 190 parcels with
  EAS records and a current assessor roll row. Not resolvable, and so not
  documented: 4417–23 Third Street, rowhouses the survey records as demolished
  and whose parcels are retired; 894 Innes Avenue; 420 Pacific Street; and the
  two dozen addresses the report itself marks "no longer extant". Coverage
  note: the Central Waterfront, Market & Octavia, Japantown and other adopted
  statements on the same page are untouched.)
- **Verified:** 2026-08-12 (Central SoMa: read all 115 pages of the statement
  and all 548 of the adoption packet. 108 numbered addresses in the narrative
  chapters, 75 property records in the catalog and 1,004 rows in the survey
  results table, naming 995 distinct APNs between them. 755 of those resolve to
  a parcel with a 2025 assessor roll row and an EAS address and become a page:
  717 new pages citing this document, 3 pre-existing pages edited by hand, and
  35 new pages that cite nothing from it because its results table records
  nothing for them. A fourth pre-existing page, 845 Market Street, was edited
  by hand although its APN carries no EAS address of its own — the survey names
  it, and the page was already here. 240 APNs do not resolve: 91 are
  condominium parcels the roll gives 0 lot area and which AGENTS.md holds back,
  88 have no 2025 roll row, and 61 have no EAS address record. Of the addresses
  named only in the narrative, these clear none of that and stay undocumented:
  95 Jack London Alley, 222–226 Jessie Street, 465 Stevenson Street, 666 Folsom
  Street, 40 Hawthorne Street, 34 Mint Street, 935 Market Street, 935 Folsom
  Street, 336 Ritch Street, 83 6th Street and 790 Folsom Street have no EAS
  record at all; 128 King Street, 271 Clara Street, 365 5th Street, 434 Brannan
  Street, 633 Folsom Street and 801 Market Street resolve in EAS to a parcel
  with no current roll row; and 357 Tehama Street and 601 4th Street are
  condominium parcels. The report's own demolished addresses — 171 Howard
  Street, 693 Mission Street, 49 4th Street, 239 Minna Street, 820 Howard
  Street, 740 Harrison Street, 365 3rd Street, 727 Folsom Street and 390 4th
  Street — are named as gone and were never candidates. Coverage note: the
  statement and the packet are read in full; nothing in this document set is
  outstanding.)
- **Verified:** 2026-08-13 (Central Waterfront: read all 43 pages, which is the
  whole archived PDF — the report, its bibliography and image list, and the
  three appendices that carry content. 11 numbered San Francisco addresses
  appear in the text. Nine of them name buildings the survey recorded, and all
  nine resolve in EAS to 8 parcels, every one of them active in `acdm-wktn`
  with a 2025 roll row: 550 18th Street and 2075 Third Street are the same
  parcel, 3994044. All 8 became new pages under `san-francisco/dogpatch/`, a
  new neighborhood directory; no page here already covered any of them, so
  none were edited. The other two numbered addresses are not documented: 118
  22nd Street, which the bibliography and footnote 32 give as the DPR form's
  address for the dwelling the text calls 718 22nd Street, has no EAS record on
  22nd Street at all; and 536 Clay Street is the Hinton Printing Company's own
  address in an 1895 bibliographic citation, not a property in the survey area.
  The parcels: 3994044 (550–560 18th), 4043001 (707 18th), 4108006 (718 22nd),
  3996004 (670–674 Tennessee), 4044052 (2130 Third), 4108003R (2360–2364
  Third), 4108003D (2476–2478 Third), 4172020 (2636–2638 Third). Coverage note:
  this document is read in full and nothing in it is outstanding, but its own
  appendices are not in it — the DPR 523 forms, the NR Status Code Matrix and
  VerPlanck's Dogpatch Historic Resource Survey are separate documents and are
  untouched, as are the Market & Octavia, Japantown and other adopted
  statements on the same SF Planning page.)
- **Verified:** 2026-08-13 (Corbett Heights: read all 261 pages of the adopted
  final. 226 distinct numbered San Francisco addresses are named — 216 in the
  study area, across the five inventories and the figure captions, and 10
  elsewhere in the city as architects' other work or Pioche's own house. 200 of
  the 216 resolve in EAS, to 193 parcels. 174 pages now cite the document: 80
  new and 94 edited, across `castro` (101), `corbett-heights` (63),
  `nob-hill` (4, a new neighborhood directory with a hand-written hub),
  `mission` (2) and one each in `chinatown`, `south-of-market`, `tenderloin`
  and `western-addition`. Five of the edited pages are hand-authored HTML and
  were edited by hand, as was the Danvers Street hub, which carries
  hand-written sections the hub generator refuses to overwrite.
  Not documented, and why: **29 are condominium parcels** the roll gives 0 lot
  area, which AGENTS.md holds back — 4343 and 4378–4380 Seventeenth; 4515,
  4547, 4569, 4627, 4655, 4658, 4666 and 4683 Eighteenth; 4594 Nineteenth; 18,
  58, 246 and 248 Caselli; 4 Corwin; 64, 180 and 272 Douglass; 54 Lower
  Terrace; 2805 and 3393 Market; 68 Saturn; 38 Yukon; 1366 Clayton; 218 and 238
  Corbett; 25 Hattie; and 32 Eagle. Three of those (58 Caselli, 238 Corbett, 25
  Hattie) are buildings the adopted 1968 survey listed, so the condominium rule
  is holding back real historic resources here, not marginal ones. **Thirteen
  are named at a number EAS has never had**: 100 Ord, 228 Douglass, 360
  Caselli, 4513 Eighteenth, 201 Corbett, 111–123 Douglass (the California
  Brewing Company site), 50 Yukon, 98 Levant, 98 Carson, 24 Mars, 4695
  Eighteenth, 4228 Nineteenth and 1 Eagle. **Five more have an EAS row with no
  parcel number**: 4502 Eighteenth, 29 Ord, 4547 and 4569 Eighteenth, and 67
  Hattie. The first two are documented on the parcel their printed range or
  1976 lot lands on (4500 Eighteenth and 31 Ord); the last three are not.
  Three addresses printed as the report's own are documented under the number
  EAS gives the parcel: 4365–4369 Seventeenth on the 166 Corbett Avenue page,
  3064 Market on 3066 Market, and 4676–4680 Eighteenth on 4678. The addresses
  the report itself
  gives as historical — 2 and 103 and 427 Falcon Street, 3084 Merritt Street,
  1018 Seventeenth Street (where 126–128 Ord stood before 1894) and 110 Ord —
  are on streets the Market Street extension erased or numbers that no longer
  exist, and were never candidates; 126 Museum Way, demolished about 2008, is
  documented as site history on the parcel that carries the address today.
  Seven rows of the 1860–1906 research table give a cross-street rather than a
  number ("Hattie between Seventeenth and Eighteenth", "Ord and Seventeenth")
  and stay unresolved. Coverage note: this document is read in full and nothing
  in it is outstanding. The Corbett Heights Neighbors newsletter archive it
  draws on is a separate source (`corbett-heights-neighbors`, pages 2–5 still
  untouched), and the Eureka Valley, Duboce Triangle, Market & Octavia,
  Japantown and other adopted statements on the same SF Planning page are
  untouched.)
- **Verified:** 2026-08-13 (Dogpatch: read all 35 pages, which is the whole
  file — 28 of them carry text and the last six are figures. 90 distinct
  numbered San Francisco addresses appear in them. 58 resolve in EAS to 60
  parcels with a 2025 assessor roll row, and all 60 are now pages: 60 new ones
  under `san-francisco/dogpatch/` (37 Tennessee Street, 12 22nd Street, 9
  Minnesota Street, 1 Third Street) and `san-francisco/potrero-hill/`, a new
  neighborhood directory with a hand-written hub holding 1202–1204 19th Street.
  Three pages that already existed were edited by hand instead: 707 18th Street
  and 718 22nd Street, both from the Central Waterfront pass, and 132–142
  Second Street in `east-cut`, which the survey names as 140–42 2nd Street for
  a second Pelton skyscraper. 63 pages cite the document. 23 of them record a
  date the survey and the roll disagree on. Not documented, and why:
  **fourteen are condominium parcels** the roll gives 0 lot area, which
  AGENTS.md holds back — 900 and 920–22 Minnesota; 724–26, 900, 901, 950, 993,
  1011, 1016–18, 1108–10, 1159–63 and 1167–69 Tennessee; and 812–14 22nd. Two
  of those are buildings the survey treats as type examples (920–22 Minnesota,
  half of a named pair, and 1108–10 Tennessee, one of the four Welch flats), so
  the condominium rule is holding back contributors here, not intrusions.
  **Fifteen are named at a number EAS has never had**: 627, 699, 750, 800–50,
  850, 1005, 1007, 1009, 1185 and 1191 Tennessee; 118, 700 and 807 22nd; 2310
  Third; and 1532 Kentucky Street, whose street was renamed and renumbered as
  Third Street. Three of those are on parcels documented under another number —
  700 22nd on the 702 22nd Street page, 2310 Third on the 2300 Third Street
  page, and 807 22nd behind 1100 Tennessee — and are recorded there as the
  survey printed them. **One has an EAS row but no active parcel**: 1095–99
  Tennessee. **One is a strong match at a number the city does not carry**: the
  Kentucky Hotel of 1902, printed "2500-03 3rd Street", which is a range across
  both sides of the street; EAS has 2501 (the Muni yard) and 2502–2504 (an
  18-unit multi-family building of 1900 on the corner of 22nd). Neither number
  is the one printed, so it stays undocumented. Coverage note: this document is
  read in full and nothing in it is outstanding, but Section 4, its own survey
  forms, is not in the file — the DPR 523 forms are a separate document and are
  untouched, as are the Eureka Valley, Duboce Triangle, Market & Octavia,
  Japantown and other adopted statements on the same SF Planning page.)
- **Verified:** 2026-08-13 (Duboce Triangle: read all 181 pages of the adopted
  draft — the ten chronological chapters, the property-type and
  architectural-style chapters, the recommendations and the bibliography. **186
  distinct numbered San Francisco addresses are named**, counting a printed
  range by its low number: most of them in Duboce Triangle itself, the rest as
  the Scandinavian and Finnish institutions of the wider Upper Market area, as
  citywide examples of a style, or as the site of the Ham and Eggs Fire. **172
  have an EAS row and 171 of those carry a parcel number.** 138 pages now cite
  the document: **24 new and 114 edited**, across `castro` (130), `mission` (5),
  and one each in `hayes-valley`, `financial-district` and `inner-sunset` (a new
  neighborhood directory with a hand-written hub, for the Henry Doelger Building
  at 320 Judah Street). Of the 38 entries in the statement's landmark-candidate
  list, **29 are documented and 9 are held back as condominium parcels**.
  Not documented, and why: **28 are condominium parcels** the roll classes
  `Condominium`, which AGENTS.md holds back — 951–955 Fourteenth; 2150,
  2179–2183, 2229–2231, 2253–2255 and 2263–2265 Fifteenth; 45–49 and
  56–58 Beaver; 45–49 Belcher; 74–76, 84–86, 164–166, 210–212,
  214–216, 222–224 and 301–303 Castro; 200 Dolores; 19–23 Henry; 47,
  201–203, 207–209, 229–231, 233, 247–251 and 255–259 Noe; and 43–45,
  71 and 151–153 Sanchez. Nine of those are candidates on the statement's own
  landmark list, so the condominium rule is holding back the buildings it most
  wanted protected. Ten of the 28 converted after the roll year their old APN
  last appears in, so EAS still carries an APN with no 2025 roll row while the
  live successor is a condominium; 229–231 Noe has an EAS row with no parcel
  number at all. **Fourteen are named at a number EAS has never had**: 754
  Fourteenth, 2272 Sixteenth, 3276 Sixteenth, 3555 Sixteenth, 3744 Seventeenth,
  4032 Seventeenth, 2168 Eighteenth, 32 Beaver, 431 Duboce, 211 Noe, 250 Noe,
  479 Market, 725 O'Farrell and 320 Sansome. Four of those are the statement's
  own misprints and are documented under the number the city carries — 754
  Fourteenth on the 80 Belcher Street page, 2272 Sixteenth and 2168 Eighteenth
  on 2272–2276 and 2168 Fifteenth, and 211 Noe on 221 Noe — with the printed
  form recorded as `address_as_surveyed`. Six are buildings the statement itself
  records as demolished (the Swedish Athletic Club, the Swedish Home for Girls,
  Finnila's Finnish Baths, the Norwegian Singing Society hall, the villa at 32
  Beaver Street, and the apartment building at 250–258 Noe Street that burned
  in 1963 and is now the Noe-Beaver Mini Park). 3555 Sixteenth is the old
  Eureka Valley branch library, which the statement itself renumbers to 1 José
  Sarria Court; 479 Market is Cliff's Variety, which is on Castro Street, not
  Market; and 725 O'Farrell and 320 Sansome are a 1905 florist's shop and an
  1859 society's rooms, both long gone. Two addresses stand on parcels the roll
  has renumbered since EAS was last refreshed and are documented on the live
  APN: 300 Castro Street (2622002, not the 2622088 EAS gives) and 2168–2174
  Market Street (3542062, not 3542017). Coverage note: this document is read in
  full and nothing in it is outstanding, but the reconnaissance survey adopted
  alongside it — the GIS field application and the spreadsheet of all 552
  properties, with their estimated dates, methods of construction, uses, styles
  and alterations — is not in the file and is untouched, as are the Eureka
  Valley, Market & Octavia, Japantown and other adopted statements on the same
  SF Planning page.)
- **Verified:** 2026-08-14 (Eureka Valley: read all 260 pages of the adopted
  final — the seven chronological themes, the property-type and
  architectural-style chapters, the evaluation frameworks, the recommendations
  and the bibliography. **325 distinct numbered San Francisco addresses are
  named**, counting a printed range by each of its numbers: most of them in the
  study area between 16th and 21st streets, the rest as landmarks "related to
  Eureka Valley" outside it, as the earlier homes and first houses of its
  builders, or as citywide style examples. **305 of them resolve in EAS to a
  parcel; the 302 that also carry a usable fact collapse onto 297 parcels, 262
  of which may be documented.** 263 pages now cite the
  document: **36 new and 227 edited**, across `castro` (258) and one each in
  `mission`, `haight-ashbury`, `tenderloin`, `glen-park` and `noe-valley` — the
  last two new neighbourhood directories with hand-written hubs. Sixteen of the
  edited pages carry hand-authored HTML and had the survey panel and source
  line inserted by hand rather than regenerated.
  Not documented, and why: **15 are condominium parcels** the roll classes
  Condominium, which AGENTS.md holds back — and the conversions have taken most
  of one Fernando Nelson row: 4138, 4140, 4141 and 4143 20th Street, including
  the towered Queen Anne at 4138 that is the most elaborate house he built on
  that block. The rest are 39 Hartford Street; 571 and 573 Liberty Street, two
  of John Anderson's five; 129 Hancock Street; 294 Collingwood Street; 19 Eureka
  Street; 3918 and 3920 20th Street; 189 Collingwood Street; 356 Collingwood
  Street; and 336 Cumberland Street.
  **Twenty more have an EAS parcel with no 2025 roll row**, so the seeder will
  not make a page for them: 4000, 4036 and 4052 18th Street (three of Nelson's);
  40 Hartford Street; 750 and 757 Castro Street (one of them Hinkel's); 158 and
  150 and 201 Eureka Street — 150 being the Bethel/Central Baptist church that
  became the Metropolitan Community Church; 3936 and 3942 19th Street; 3525 16th
  Street; 482 Liberty Street; 3943 17th Street; 179 Douglass Street; 617 and 627
  Castro Street; 72 Collingwood Street, Mayor P. H. McCarthy's house; and 300
  Cumberland Street, the pair of 1906 earthquake cottages the statement calls the
  study area's one resource directly associated with the earthquake and fire.
  One of those twenty is documented anyway: EAS gives the Swedish-American Hall
  the retired APN 3542017, but the building already has a page under its current
  parcel 3542062, and that page carries the citation — which is why 263 pages
  cite the document against 262 documentable parcels.
  **Fourteen are named at a number EAS has never carried**: 406 and 709 Castro
  Street, 4062 and 4103–4105 18th Street, 4032 17th Street, 17 and 76
  Collingwood Street, 4448–4450 Douglass Street, 450 Sanchez Street, 1074
  Guerrero Street, and two of the report's own misprints — 2 Hartford Street,
  where the recommendations mean 20, and 4144–4150 Collingwood Street, where
  they mean 18th. **Six more have an EAS row with no parcel number**: 511 Castro
  Street, 3897 and 3988 18th Street, 4400 19th Street, and 65 and 234
  Collingwood Street. 1274 Market
  Street resolves, but the only thing the statement says about it — that it is
  the Swedish-American Hall — is a misprint for 2168–2174 Market Street, so it
  gets no page and the disagreement is recorded on the hall's own. The buildings
  the statement itself calls no longer extant — 406, 470–476 and 511 Castro
  Street, 17 and 76 Collingwood Street, the Douglass and Everett and McCreery
  buildings, the Trinity Methodist Episcopal church and the Twin Peaks Lodge Hall
  — were never candidates. Coverage note: this document is read in full and
  nothing in it is outstanding. The 2015 Citywide Historic Context Statement for
  LGBTQ History in San Francisco, which it quotes at length and defers to, is a
  separate document and is untouched, as are the Market & Octavia, Japantown and
  other adopted statements on the same SF Planning page.)
- **Verified:** 2026-08-14 (Glen Park: read all 118 pages, which is the whole
  archived PDF — the introduction and findings, the methodology, the regulatory
  framework, the cultural context, the property-type overview, the seven
  property evaluations, the district analysis, the impacts and mitigation
  chapters, the bibliography, and the four appendices, of which A-1 and A-2 are
  maps, B is the project description and C is a cover sheet with no DPR forms
  behind it. **58 distinct numbered San Francisco addresses are named**,
  counting a printed range by each of its numbers: 17 on Chenery Street, 14 on
  Diamond, 10 on Brompton, 5 on Bosworth, 4 on Wilder, 2 each on Joost and
  Lippard, and one each on Arlington, Congo, Monterey and Mission. **52 have an
  EAS row and 50 of those carry a parcel number** — the two that do not are 2856
  and 2901 Diamond Street. 44 pages now cite the document:
  **44 new and 0 edited**, all under `san-francisco/glen-park/`, across ten new
  street directories — chenery-street (16), brompton-avenue (10), diamond-street
  (5), bosworth-street (4), wilder-street (3), joost-avenue (2), and one each on
  arlington-street, congo-street, lippard-avenue and monterey-boulevard. Seven
  of the eight parcels the evaluation surveyed intensively are documented; the
  eighth, 23–25 Brompton Avenue, is documented as two pages because its Lot 030
  has since been split into Lots 033 and 034. Not documented, and why: **45
  Wilder Street** is now four condominium APNs on mapblklot 6745101, which
  AGENTS.md holds back. **The Glen Park BART power station** (Block 6745, Lot
  066) is an active parcel with a 2025 roll row, but the report gives it no
  street number and EAS carries no address for the parcel at all, so one of the
  eight evaluated properties has no page. **Six are named at a number EAS has
  never had**: 107 and 702 Chenery Street, 612 Bosworth Street, 2440 and 2909
  Diamond Street, and 2862 Diamond Street. 107 Chenery is the report's own
  caption misprint for 701 and is recorded on that page; 2440 Diamond is a
  firehouse the report calls no longer extant; 2909 Diamond is where the Glen
  Park Branch Library stood before BART, recorded on the station's page; 702
  Chenery is the Enterprise Steam Beer Saloon of 1898–1920 and 612 Bosworth the
  Mission Building Company's own address, neither of which the city carries;
  2862 Diamond is the assessor's high number for a parcel EAS tops out at 2860.
  **Two more resolve but are not documented**: 180 Lippard Avenue, where the
  only thing the report says is which named individual lived there, which the
  privacy rules withhold; and 1650 Mission Street, the Planning Department's own
  office in five footnotes, not a property in the survey. The Glen Park BART
  station is documented on the APN the report itself gives (6755026) — EAS
  carries 2901 Diamond Street with no parcel number, and the address point falls
  inside that parcel. Coverage note: this document is read in full and nothing
  in it is outstanding, but the DPR 523A and 523B forms its Appendix C promises
  are not in it, and the Planning Department's companion survey, "Glen Park Area
  Plan HRE: West of Lippard and NCT" (SFPD 2010) — which holds the DPR forms for
  the five buildings it found California Register-eligible and for 24 more — is
  a separate document and is untouched, as are the Market & Octavia, Japantown
  and other adopted statements on the same SF Planning page.)
- **Verified:** 2026-08-14 (India Basin: read all 120 pages, which is the whole
  archived PDF — the seven chronological context chapters, the property-type
  and recommendations chapters, the bibliography, Appendix A (three scanned
  Sanborn sheets of 1899–1900, 1913–15 and 1948–50, pp. 56–58, images with no
  text) and Appendix B, which holds 38 DPR 523A Primary Records, 13 523B
  Building, Structure and Object Records and one nine-page 523D District
  Record. **50 distinct numbered San Francisco addresses are named**, counting a
  printed range by the number the survey files it under: 39 on Innes Avenue, 3
  on Middle Point Road, 2 each on Earl and Hawes streets, and one each on
  Hunters Point Boulevard, Galvez Avenue, Jerrold Avenue and Revere Avenue. The
  ten owner and consultant addresses the Primary Records print — including 4000
  Third Street and 671 Illinois Street — are withheld under the privacy rules
  and are not counted. **41 of the 50 resolve to a parcel with an EAS address
  and a 2025 assessor roll row.** 43 pages now cite the document: **40 new and 3
  edited**, all under `san-francisco/bayview-hunters-point/` — innes-avenue
  (32), hudson-avenue (3), middle-point-road (3), hawes-street (2), and one each
  on earl-street, griffith-street and hunters-point-boulevard, six of those
  seven being new street directories. The three edited pages — 881, 900 and 911
  Innes Avenue, from the Area B pass — carry hand-authored HTML and had the
  survey panel, the new spec rows and the source line inserted by hand rather
  than regenerated. Of the eight parcels in the boat-yard district the survey
  proposed, four are documented (4629A/010 as 900 Hudson Avenue, 4630/002 as
  890 Hudson, 4646/001 as 901 Hudson, and 4646/002 as 404 Griffith Street, the
  parcel the district record addresses as 900A Innes Avenue). Not documented,
  and why: **six parcels are active, addressed and off the current roll** —
  their APNs last appear on the 2023 roll, so the seeder makes no page — namely
  702 Earl Street (the Heerdt boat yard of 1935, one of the four properties the
  survey found individually eligible), 840 Innes Avenue (the Hunters Point
  Restaurant), and the four remaining district parcels 4630/006, 4645/010,
  4645/010A and 4645/011, which hold the Allemand Brothers yard and its office
  of about 1930. **Five are named at a number EAS has never had**: 850 Innes
  Avenue (Pop Anderson's own house, and the address the 1976-survey list and
  the condition chapter give the Hunters Point Restaurant), 892 Innes (his
  boat-building shop and planing mill on the 1913–15 Sanborn, gone), 901 Innes
  (the Hunters Point School of 1911–1930, removed), 615 Galvez Avenue and 690
  Jerrold Avenue (the Hunters Point Co-operative Society's store of 1939 and
  the house it started in). Three more of the report's own numbers are
  documented under the number the city carries: 5 Earl Street and 700 Innes
  Avenue on the 740 Earl Street page, and 904½ Innes Avenue on 904 Innes, each
  with the printed form recorded as `address_as_surveyed`; 700A Innes Avenue is
  the report's own earlier number for 702 Earl Street, which has no page. 1109
  Revere Avenue is a grocer's shop named only as an owner's business and is
  withheld under the privacy rules. Two vacant lots the survey folds into the
  930 Innes Avenue record, 934 and 936 Innes, are documented within that page
  rather than as pages of their own, and so is 4646/005A, which carries no
  street address. Coverage note: this document is read in full and nothing in it
  is outstanding. The Market & Octavia, Japantown and other adopted statements
  on the same SF Planning page are untouched.)
- **Verified:** 2026-08-15 (Inner Mission North: read all 62 pages, the whole
  file — the introduction and methodology, the historical synthesis, the
  property-type overview, the goals and priorities chapter, the survey
  findings (five district/area contributor lists, the individual-significance
  list and the designated-resources list), the recommendations and the
  bibliography. **453 distinct numbered San Francisco addresses are named**,
  counting a printed range by its low number. **449 resolve to a parcel with
  an EAS address record.** Of those, **392 resolve to a parcel with a 2025
  assessor roll row that is not a condominium unit**, and 391 pages now cite
  the document (two of the addresses, 3165-3197 16th Street and 417-427
  Guerrero Street, name the same parcel): **84 new pages and 307 edited**, all
  under `san-francisco/mission/` except six parcels a neighboring Castro pass
  already gave pages under `san-francisco/castro/` (15th Street 1906 and 1912,
  16th Street 3310, 3314 and 3336, and Dolores Street 114). Not documented, and why: **57 resolve
  to a parcel that is not on the current roll**, of which 56 are condominium
  or commercial-condo unit parcels — 54 the roll classes `Condominium` (one of
  them, 330 South Van Ness Avenue, only after following its own retired,
  since-converted APN forward) and two `Commercial Store Condo`, at 1875
  Mission Street and 2931 16th Street — which AGENTS.md holds back, and one,
  1886-1898 Mission Street, is the Louis Roesch Company plant the
  report itself calls "to be demolished 2006," now off the secured roll
  entirely with no successor parcel of any kind. **Four have no EAS address
  record at all**: 565 14th Street, 390-398 Guerrero Street, 72-74 Ramona
  Avenue, and 1538 Valencia Street — the last is where CHL plaque No. 791
  places the 1881 site of the Bancroft Library, moved to Berkeley in 1906.
  Coverage note: this document is read in full and nothing in it is
  outstanding. The Market & Octavia, Japantown and other adopted statements on
  the same SF Planning page are untouched.)
- **Verified:** 2026-08-15 (Inner Sunset: read all 238 pages, the whole file —
  the general introduction, the rural years (1850s–1887), the suburban years
  (1887–1902) including its "surviving nineteenth century houses" catalog and
  1900 census analysis, the urban years (1903–1960s) including Windsor
  Terrace, the N-Judah and its 1910 census analysis, the architecture and
  building types chapter (builders and architects, residential styles,
  commercial buildings, apartment buildings, churches, institutional and
  civic buildings, and buildings of the 1950s–60s), and the bibliography.
  **349 distinct numbered addresses are named**, counting a printed range by
  its low number except where the range itself spans two live parcels (see
  "Cautions" above). **329 resolve to a parcel with an EAS address record**,
  to 314 distinct parcels. Of those, **302 resolve to a parcel with a 2025
  assessor roll row that is not a condominium unit**, and 302 pages now cite
  the document: **301 new pages and 1 edited** (320 Judah Street, already
  documented from the 2022 Duboce Triangle statement), all under
  `san-francisco/inner-sunset/`. Not documented, and why: **12 resolve to a
  parcel not on the current roll or not a building** — 3 are condominium
  units (1209 and 1211 Second Avenue, 5 Hugo Street), and 9 have no 2025
  secured-roll row at all (504 Hugo Street; 1285 and 1307 Fifth Avenue; 1285
  Fourth Avenue; 1314 Sixteenth Avenue; 1455 Irving Street, the Kleinclaus
  service station the statement itself says was "demolished in 2018"; 1491
  Eighteenth Avenue; 1738 Ninth Avenue; and 430 Judah Street). **20 named
  addresses have no EAS record at all**: most are early Ninth Avenue and
  Irving Street commercial buildings the statement itself says were
  demolished, moved, or completely rebuilt (620, 811, 826 and 830 Irving
  Street; 1261, 1301 Ninth Avenue; 1332 Irving Street; 1350 Tenth Avenue; 235
  Kirkham Street; 1305 Seventh Avenue, an 1889 house the statement says was
  moved to 627-633 Irving Street in 1913; and 1343 Seventh Avenue, another
  19th-century house; 1328 Fourteenth Avenue), five are outside the Inner Sunset
  altogether and cited only as an architect's or builder's other work (1151
  Post Street; 21-23 Beulah Street; 225 Moncada Way; 1719 and 1739 Waller
  Street), one is a pre-addressing street name the statement doesn't resolve
  itself (545 K Street), and the statement never gives a street number for
  either the second St. Anne of the Sunset church building or the surviving
  1908–1909 Laguna Honda School building (now Independence High School) — both
  stay unresolved rather than guessed. Coverage note: this document is read
  in full and nothing in it is outstanding. The Inner Sunset Park Neighbors'
  companion "Evaluative Framework" and the related Sunset District Residential
  Builders statement, both linked from the same SF Planning project page, are
  untouched.)
- **Verified:** 2026-08-15 (OMI: read all 64 pages, the whole file — the
  introduction and methodology, the historical synthesis for each of the
  four sub-neighborhoods (natural history through the 1970s), the property
  types addendum with its per-neighborhood building-type captions, the
  resource-registration significance findings, the goals and priorities, and
  the bibliography. There is no appendix inventory table. **40 distinct
  numbered addresses are named**, counting a printed range by its low number;
  one of them (55 Woodward Street, the site of Jose de Jesus Noe's ranch
  house) is outside the Subject Area entirely and was not pursued. Of the
  **39 addresses within the OMI district, 38 resolve to a parcel with an EAS
  address record and a current, non-condominium assessor roll row** (one,
  501–505 Faxon Avenue, only after following its retired APN 6934009 forward
  to its current 6934029). All 38 are new pages: 23 under a new
  `san-francisco/oceanview-merced-ingleside/` (Ocean View, Ingleside and
  Merced Heights streets, matching the EAS analysis-neighborhood name), 13
  under a new `san-francisco/ingleside-terraces/` (the Ingleside Terraces
  streets, which resolve to the separate `West of Twin Peaks` EAS category —
  split out on the Corbett Heights/Castro precedent rather than filed under a
  future catch-all), and 2 under the existing `san-francisco/outer-mission/`
  (2301 San Jose Avenue and 1 Sergeant John V Young Street). Not documented,
  and why: **5 Plymouth Avenue has no EAS address record at all** — EAS
  carries only 1 and 3 Plymouth Avenue at that corner, neither with a parcel
  number. Three genuine date conflicts between this document and the
  assessor roll are recorded on their pages rather than resolved: 1345 Ocean
  Avenue (1921 in the narrative, 1923 in a caption, 1909 on the roll), 215
  Randolph Street (circa 1878 here, 1907 on the roll), and 301 De Montfort
  Avenue (1928 here, 1939 on the roll). Coverage note: this document is read
  in full and nothing in it is outstanding. The Market & Octavia, Japantown
  and other adopted statements on the same SF Planning page are untouched.)
- **Verified:** 2026-08-16 (Market & Octavia: read all 136 pages, the whole file
  — the introduction and definition of the plan area, the methods and
  previous-surveys chapters, the eight chronological context chapters, the
  Industrial Employment context with its union directory, the property-type
  chapter, the bibliography, and Appendices A through E. **322 distinct numbered
  San Francisco addresses are named**, counting a printed range by its low
  number: 98 in Appendix A, 148 in Appendix D (of which none overlap Appendix A),
  and about 90 in the narrative chapters and Table 2. **264 of them resolve to a
  parcel that may be documented**, collapsing onto 260 parcels — nine of those 264
  only by following the appendix's own block and lot rather than its printed
  address, and one by rejecting the parcel the printed address's coordinates fall
  in (224 Guerrero Street; see "Cautions" above). 260 pages now cite the
  document: **158 new and 102 edited**, across `mission` (139),
  `south-of-market` (46), `castro` (38), `hayes-valley` (32), `tenderloin` (3),
  `haight-ashbury` (2) and `western-addition` (1); no new neighbourhood or street
  directory was needed. One further page was seeded and cites nothing from the
  document — 1659 Market Street, whose parcel the appendix's printed address
  pointed at before the block and lot moved the finding next door to 1663.
  Not documented, and why: **31 are condominium parcels** the roll classes
  Condominium, which AGENTS.md holds back — 54, 61 and 65 Pearl Street; 73 and 84
  Elgin Park; 176, 251, 255, 267 and 281 Clinton Park; 19 Rosemont Place; 440
  14th Street; 1918 and 1983 15th Street; 3330 and 3394 16th Street; 321 and 349
  Church Street; 25 and 272 Dolores Street; 256 and 260 Guerrero Street; 14, 30
  and 42 Otis Street; 74 and 90 12th Street; 375 Grove Street; 555 Fulton Street;
  41 Van Ness Avenue; and 1500 Mission Street, the Coca-Cola bottling warehouse
  that Splendid Survivors recorded. **28 are named at a number EAS has never
  carried**: 1 Van Ness Avenue; 100 Page Street; 100 South Van Ness Avenue; 101,
  106, 108, 112, 154 and 227 Valencia Street; 1022 and 751 Golden Gate Avenue;
  125 12th Street; 1360 and 1582 Market Street; 1400 Howard Street; 155 10th
  Street; 155 Grove Street; 1536 Mission Street; 1841 and 2091 15th Street; 1927
  Market Street; 208 Dolores Street; 2698 16th Street; 271 Hayes Street; 30 Otis
  Street; 316 14th Street; 54 Waller Street; and 69 9th Street. Eleven of those
  are the union halls and labour offices of Table 2, on the Valencia Street and
  Tenth Street block faces the Central Freeway took; the rest are buildings the
  report itself calls no longer extant, or numbers the city has since retired.
  **One is a second appendix row on a parcel that cannot have a page**: the
  appendix lists 134 10th Street twice, once per parcel, and block 3510 lot 007
  has an active parcel and a 2025 roll row but no EAS address at all. Coverage
  note: this document is read in full and nothing in it is outstanding. The
  Market & Octavia Historic Resources Survey it was written to accompany — the
  DPR 523 forms for some 1,500 properties built before 1961 — is a separate
  document and is untouched, as are the Japantown and other adopted statements
  on the same SF Planning page.)
- **Verified:** 2026-08-17 (Mission Dolores: read all 104 pages, the whole file
  — the introduction and project history, the field, research and evaluation
  methodology, the eleven chronological context chapters from Ohlone
  ethnography to Mission Action Plan 2020, the property-type chapter, Part IV's
  survey findings, the evaluative framework, the individually eligible
  properties, the eligible districts, the recommendations and the bibliography.
  **83 distinct printed address forms are named**, counting a printed range by
  its low number, resolving to **74 distinct parcels**. **66 of the forms
  resolve to a parcel that may be documented**, collapsing onto **62 parcels
  and 62 pages: 10 new and 52 edited**, 44 under `san-francisco/castro/` and 18
  under `san-francisco/mission/`; no new neighbourhood or street directory was
  needed. Five of the 66 resolve only by following the assessor's own address
  rather than the statement's printed one — 3703 and 3697 17th Street, 3750
  18th Street, 450 Church Street and 3250 18th Street, which the roll numbers on
  Church, Dolores, Sanchez and Shotwell. Not documented, and why: **14 forms, on
  12 parcels, are condominium units or parcels whose live successors are**,
  which AGENTS.md holds back — 154 Dolores Street, 200 Dolores Street, 718
  Church Street, 93 Cumberland Street (with 651 and 655 Dolores Street) and 48
  Landers Street resolve to a retired APN whose successors are condominium
  units, and 96 Cumberland Street, 216 Dorland Street, 229 Dolores Street,
  38–44 and 83–85 Sharon Street, 574–576 Church Street and 3663–3665 17th
  Street are condominium units outright; between them they take out five of the
  18 individually eligible properties and the Second Church of Christ,
  Scientist. **3 name a number EAS has never carried**: 208 Dolores Street,
  cited only in the bibliography, and the two *Here Today* rows printed as
  3639-3641 and 3650-3652 15th Street, a street that stops well below 3500 —
  both numbers exist on several of the neighbourhood's other numbered streets
  and the statement gives nothing to choose between them. Coverage note: this
  document is read in full and nothing in it is outstanding. Its own missing
  parts are separate documents: the district summaries and map Part IV says are
  attached, Appendix I's archeological zones, and Carey & Co.'s *Revised
  Mission Dolores Neighborhood Survey* of 2009 with the DPR 523A/523B forms
  behind it. The Japantown and other adopted statements on the same SF Planning
  page are untouched.)
- **Verified:** 2026-08-21 (Market & Octavia, publish loop closed — bookkeeping
  only, no page edited. PR #114 put the batch on the pages but left
  `findings/sf-context-statements/market-octavia-hcs.json` at `stage: resolved`
  with no `publish` block on any of its 496 entries, so the next publisher would
  have re-published all 425 resolved findings onto the 260 pages that already
  carry them. Every resolved finding was re-checked against its page's
  `data.json` before being marked, and **425 of 425 are on the page**: 213 match
  their record text outright, 77 are carried by the Appendix A line in
  `historic_survey` and 135 by the Appendix D line — the reworded ones are the
  publisher re-expressing the fact, which is the contract, not a miss. The file
  is now `stage: published`: **425 `published`** against PR #114 and **71
  `declined`** — 39 findings on the condominium parcels listed above, 31 at
  numbers EAS has never carried, and 1 the second 134 10th Street appendix row
  on block 3510 lot 007. Nothing in the document is outstanding. **The lesson
  for the next publisher: mark the findings file in the same PR that edits the
  pages.** `check.py --stats` is where this shows up — a `resolved` column above
  the `published` column is either work to do or a loop someone forgot to
  close, and telling the two apart costs a full verification pass.)
- **Verified:** 2026-08-22 (Van Ness Auto Row: read all 73 pages of the adopted
  survey. **195 distinct printed address forms**, yielding **453 findings** —
  one per fact, not per passage: a construction record and a survey evaluation
  for each of the 112 buildings evaluated on DPR 523 forms, the same pair for
  the 44 identified but not evaluated, and 118 narrative facts (architects and
  builders, first tenants, garage capacities, building names, and the buildings
  the survey records as gone). **352 resolve to a parcel that may be
  documented, on 133 pages: 122 new and 11 edited**, across `tenderloin` (46),
  `nob-hill` (24), `western-addition` (18), `russian-hill` (15), `hayes-valley`
  (13), `mission` (8), `pacific-heights` (7), `presidio-heights` (1) and
  `haight-ashbury` (1). Not documented, and why: **82 findings name a number
  sf-eas-addresses has never carried** — 1644, 1650 and 1670 Pine Street among
  them, all three extant buildings the survey evaluated, whose numbers the city
  has since dropped; **30 have an EAS row that joins to no parcel**; **4 are
  condominium parcels**, which AGENTS.md holds back; and **1 names City Hall
  Avenue**, a street taken for the Civic Center that EAS no longer holds.
  **18 conflicts are stated on pages and reconciled on none.** Coverage note:
  this document is read in full and nothing in it is outstanding. Its own
  appendices are separate documents and are untouched: the DPR 523 forms for
  the 112 buildings, the Pine Street district record, and the map of the
  corridor. **What the run learned, beyond the cautions above:** the resolver
  looked up only the low end of a recorded range whenever a finding also
  carried that number on its own, which lost every building whose low number
  has been retired — 550–590 and 731–799 Van Ness Avenue among them — and it
  now expands the range; and a survey that prints its own assessor block *and*
  lot can choose between the parcels a range spans today, which is reading the
  record rather than adjudicating it.)
- **Verified:** 2026-08-22 (Carnegie branch libraries: read all 43 pages of the
  January 2001 nomination. **2 numbered San Francisco addresses in the whole
  document**, both other work by one of its architects: 333 Grant Avenue, the
  Home Telephone Building of 1908, and 455 Fair Oaks Street, the Church of the
  Holy Innocents of 1890, both by Ernest Coxhead. **1 resolves and is
  published** — 455 Fair Oaks Street, a new page, carrying the one conflict the
  batch produced (the nomination dates the church to 1890, the 2025 roll dates
  the parcel to 1904). 333 Grant Avenue is a condominium today and is declined.
  **The seven Carnegie branches the document is about carry no street number
  anywhere in it**, so none of them can be resolved from this source; that is
  the finding, not a shortfall in the pass. Coverage note: this document is
  read in full and nothing in it is outstanding.)
- **Verified:** 2026-08-22 (North Beach: read all 269 pages of the adopted PDF
  — the eleven narrative chapters, the regulatory and recommendation lists and
  all four appendices. 1,225 numbered-address mentions; 630 findings; 547
  resolve to a parcel with an EAS address and an active 2025 roll row, 546 of
  them now on **349 pages** — 339 new and 10 edited — across `north-beach`
  (251), `chinatown` (68), `russian-hill` (25) and one each in `nob-hill`,
  `marina` and `financial-district`. One resolved finding is declined: the
  California State Landmark number for the Third Baptist Church site, because
  1640 Grant Avenue is a hand-authored page that already documents the site
  from the State's own registration application and this source gives no
  designation year, so a dated timeline entry would have invented one.
  **83 unresolved**, in four groups: 35 where the recorded range has since been
  split across parcels and the record names no single lot (the Romeo flats rows
  are most of these — 19–33 Medau Place is eight parcels today); 34 with no EAS
  record at all, which is where most of the narrative's lost buildings sit (620
  Vallejo, 638 Union, 599 Jackson, 631 Green, 649 Broadway, 14–18 Osgood, 683
  Green); 7 condominium parcels the directory contract holds back; 3 EAS rows
  that carry no parcel number; and Washington Square itself, which has no street
  number. What the pass taught, beyond the cautions above: **a `conflict` on a
  finding is not always an address conflict** — `resolve_eas.py` treated every
  one as a disagreement with a second recorded address and printed `"290
  Lombard Street" against "None"` into eighteen methods before it was fixed;
  and **the resolver had no way to act on the lesson the module already
  wrote down** after Van Ness about thin streets, so `--area-from-nhood` and a
  `manifest` subcommand were added here rather than the paths being
  hand-patched again.)
- **Verified:** 2026-08-23 (Japantown: read all 112 pages of the file SF
  Planning serves as the adopted "Japantown Historic Context Statement (Revised
  2011)", which is the May 2009 final draft. 130 candidate numbered-address
  mentions over 94 distinct printed addresses; 91 are San Francisco properties
  the statement documents and 3 are rejected — the consultants' own office at
  724 Pine Street, a Berkeley address at 1538 Parker Street, and "136 Pine
  Street", which is the footnote number 136 run onto the caption "Pine Street
  Laundry, 1946". 125 findings: 83 resolved onto 53 parcels and published (51
  new pages, 2 existing edited), 39 unresolved, 3 rejected. The unresolved are
  what redevelopment did to the neighborhood: 26 addresses have no EAS record at
  all — 1500, 1516, 1609, 1661, 1690, 1705 and 1760 Post; 1698, 1717, 1823,
  1826, 1858 and 1898 Sutter; 1901, 1905, 1919 and 1831 Bush; 1623 Webster; 1617
  Gough; 1661 Octavia; 1612 and 1859 Fillmore; 1534 and 1669 Geary; 1540 Ellis;
  1433 Divisadero; 1440 and 1620 O'Farrell — three are printed ranges that
  genuinely span several parcels today (2115–2125 and 2226–2232 Bush, a row of
  six houses and a pair of lots; 1717–1719 Webster, one duplex on two lots), two
  are condominium parcels the roll gives zero lot area (1409 Sutter, 2255 Bush,
  2130–2140 Bush), and 1808A Sutter Street has no EAS row for its lettered
  number. Two addresses named only as households (1812 Bush, 1628 Post) were not
  extracted. Coverage note: this document is read in full and nothing in it is
  outstanding; its appendix maps are images with no text layer, and the Japantown
  Better Neighborhood Plan's own historic property survey, the April 2008
  Japantown draft context statement on the S3 archive and the Japantown Task
  Force data sheets it cites are separate documents and are untouched.
  **What it taught, beyond the per-document notes above:** a printed range whose
  high end is abbreviated ("1843-47") was expanded literally by
  `resolve_eas.py` into 47–1843 and came back spanning eighty parcels, and a
  number whose EAS row carries no parcel of its own was placed by its point onto
  a neighbouring lot and outvoted three numbers that stated a parcel, declining
  the extant National Register building at 1940–1946 Fillmore Street. Both are
  fixed in the tool. And `seed_pages.py names` missed two real personal names
  because DBI writes them behind a "one-stop:" prefix with no role label
  anywhere near them; that is fixed too, and the names are on the redaction
  list.)
- **Verified:** 2026-08-24 (North Beach, Van Ness Auto Row, Market & Octavia,
  Mission Dolores and `digitalsf/sfp-23`, re-run in `report` mode against a
  `resolve_eas.py` that no longer lets a point-placed parcel outvote the ones
  EAS states. **80 entries were candidates** — `unresolved` with a method saying
  the range spans more than one parcel — and **21 now resolve**: 7 in North
  Beach, 1 in Van Ness Auto Row, 13 in SFP 23. Market & Octavia and Mission
  Dolores have no candidates and were unchanged. The 7 North Beach entries are
  the ones this pass published, because they were the only newly-resolvable
  candidates carrying no publish decision; the other 14 were already `declined`
  under the old behaviour and were left for a human to reopen, since their
  decline note now states something the tool no longer believes. **6 pages** —
  545 Green Street, 1630 Grant Avenue and 843 Filbert Street new; 1445 Grant
  Avenue, 1859 Powell Street and 55 Osgood Place edited. Every one of the seven
  was checked against the assessor's `property_location` before publishing, and
  three of them are recorded there as the survey's full range on one parcel.
  What the pass taught, beyond the cautions above: **a closed findings file is
  not a settled one** — `report` over the five closed files also showed 93
  entries whose resolution has drifted since it was written for reasons that
  have nothing to do with this fix, every one of them already `published` (77)
  or `declined` (16), so a blanket `apply` over any of these files would
  silently overwrite hand judgement. Mission Dolores is the
  worst of them: a fresh `apply` would drop all 14 of its `rejected` entries and
  take it from 66 resolved to 44. *Scope a re-run to the entries you mean to
  change, and diff before you write.*)- **Verified:** 2026-08-24 (Russian Hill: read all 60 pages of the M-Files copy
  — the historical context, the architecture and architects chapters, the figure
  captions, the footnotes, the bibliography and the twenty-one-page Appendix I.
  298 numbered-address mentions by a mechanical scan of the OCR, plus several
  the OCR hides in run-ons. **109 findings over 104 distinct addresses: 67
  resolved, 41 unresolved, 1 rejected; 57 published on 48 pages, 10 declined.**
  The 48 pages are 44 new and 4 edited, across `russian-hill` (26),
  `nob-hill` (5), `tenderloin` (5), `financial-district` (4), `pacific-heights`
  (4), `western-addition` (2), `south-of-market` (1) and `marina` (1) — the
  spread comes from the architect biographies, not the study area. Ten
  findings carry a conflict; the six on published findings are stated on their
  pages' `unknowns`, and nineteen construction dates disagree with the assessor
  in `building.completed_conflict`. None adjudicated.
  Not documented, and why: **the historical Larkin and Polk numbers** the report
  prints for demolished buildings are historical and were repointed at the
  current number the report itself gives, except 2519 Larkin, whose site the
  report spreads over two of today's parcels; **eight resolved parcels carry no
  row on the assessor's secured roll**, so the seeder makes no page for them —
  945 and 947 Green, 2555 Larkin, 2500 Steiner, 2000 and 2006 Washington and
  1925 Gough, several of them the 1920s co-operative apartment houses the report
  itself describes; **2652 Polk Street's own parcel is retired** and its EAS
  point falls in the 1299 Lombard parcel next door, so both its findings were
  declined rather than published onto a building the report describes
  differently; **nine printed ranges now span two
  parcels apiece** — 1249-1251 and 1271-1275 Lombard, 1326-1328, 1330-1332 and
  1342-1344 Greenwich, 1376-1392 and 1351-1361 McAllister, and 870-874 and
  2240-2268 Chestnut — and the report names no parcel, so none was placed;
  **five parcels are condominiums** the directory contract holds back
  (1268-1270 and 1269 Lombard, 1324 and 1330 Greenwich, 1167-1169 Green);
  **1205 Filbert Street and 2061 Hyde Street, which the OCR runs together as one
  address, are two parcels today**, so choosing between them would be
  adjudicating; and **twenty-six addresses have no EAS record at all**, among
  them 2501, 2503 and 2513 Larkin, 2601, 2615 and 2650 Polk, 532 Clay, 632
  Montgomery, 318 Post, 236 Stockton, 134 Sutter, 321 Davis, 1234 Union,
  205-209 California, 285 Second and 1940 and 1960 Pacific — the last two being
  Boss and Quandt apartment towers the report documents. Ten printed addresses were never candidates: five appear solely as
  somebody's home, one is in Alameda, and four are given by cross street with no
  number.
  What the pass taught, beyond the cautions above: **a source that prints both a
  historical and a current address will silently resolve on the wrong one**, because
  the historical number is usually still a live address somewhere on the same
  block — see the renumbering caution above; and **`resolve_eas.py` could not
  look up a street a source spells out**, because EAS holds the numbered streets
  as zero-padded ordinals (`02ND`, `24TH`). That killed 285 Second Street at the
  street, not the number. The tool now maps spelled-out ordinals to EAS's form
  and says so in the method. The Parkside statement (issue #56) was fetched to
  `research/corpora/sf-context-statements/parkside-hcs.pdf` in the same session
  and **not read** — this batch was much larger than one block suggested.)
- **Verified:** 2026-08-24 (Parkside: read all 58 pages of the adopted PDF, the
  whole file — the introduction and methodology, Part 1's suburbanisation
  context, Part 2's history from natural history through land ownership, the
  roadhouses, the Parkside Realty Company, the Boss Ruef graft trials, the
  1908 cottages, Pinelake Park, the Improvement Club, patterns of development
  and demographics, Part 3's property types and its six Notable Buildings, the
  three lists under "Other Structures of Interest", Next Steps, the Conclusion,
  every figure caption, every footnote and the bibliography. There is no
  appendix inventory table and the report prints no APN anywhere. **160
  address-level facts were found, 158 of them carrying a street number across
  149 distinct number-and-street pairs** — 59 from the 1908 Parkside Cottages
  list, 65 from Other Residential, 11 from Commercial/Civic/Religious and 25
  from the Notable Buildings write-ups, captions and footnotes. **151 resolve
  to a parcel**, on 142 distinct parcels, and **147 are published on 142
  pages**: 141 new pages and 1 edited, 141 of them under
  `san-francisco/sunset-parkside/` and one under
  `san-francisco/west-of-twin-peaks/` (800 Taraval Street, a corner parcel the
  assessor addresses as 2399 18th Avenue). **One conflict is stated** in a
  page's `unknowns` — the 1920 deed conditions at 2516 23rd Avenue requiring a
  $2,500 house against a construction permit valuing it at $1,500 — and **49
  construction dates disagree with the assessor**, all in
  `building.completed_conflict` and none adjudicated; 41 of those are 1908
  cottages against roll years from 1906 to 1916. Not published, and why: **four
  resolved findings were declined as duplicates** of a fuller entry from the
  same statement on the same page (the p. 50 list entries for 1830 Taraval
  Street, 2250 Ulloa Street, 2476 20th Avenue and 2514 23rd Avenue, each of
  which also has a caption carrying a firm year, a builder or a style).
  **Nine findings stay unresolved**: four have no EAS record at all (2532 22nd
  Avenue, 2454 and 2458 28th Avenue, 2499 30th Avenue — three of them a digit
  or two off a number that does exist, which is exactly the near-miss not to
  stretch), one is the demolished American Seed and Nursery building at 1550
  Taraval Street that the report itself calls no longer extant, one is a
  condominium (2337 Taraval Street), one is a printed range now split across
  two parcels with no parcel named (1634-44 Taraval Street), and two are
  Notable Buildings the statement gives no street number for — the Trocadero
  Inn, located only as "in the area now known as Sigmund Stern Grove", and
  Abraham Lincoln High School, located only as "24th Avenue between Quintara
  and Rivera streets". Never candidates, and so not recorded at all: five
  buildings given by cross street with no number, four photograph captions that
  give a number but assert nothing datable, and four addresses that appear only
  as a named person's home. What the pass taught, beyond the cautions above:
  **a generic inventory entry published next to a specific caption entry from
  the same source is a duplicate on the page's timeline**, which is why four
  were declined — check for it in any statement carrying both a list and a
  narrative; and **`seed_pages.py names` reports nothing once the pages exist**,
  because it only inspects parcels still marked seedable, so the privacy pass
  has to read the `data.json` files the run just wrote rather than trusting the
  command. `fetch_keyed` also crashed on a zero-key fetch, unlinking a
  `.partial` file no batch had ever created; fixed in this run. Coverage note:
  this document is read in full and nothing in it is outstanding. The Oceanside
  and Sunset District Residential Builders statements, both on the same SF
  Planning page and both covering neighbouring parts of the Sunset, are
  untouched.)
- **Verified:** 2026-08-24 (Oceanside: read all 28 pages of the adopted PDF,
  the whole file — the historical context, the synthesis for the Sunset District
  and then the Oceanside itself (the early community, Carville and its streetcar
  houses, the 1906 refugee shacks, the neighbourhood name, the 1909 street
  renaming, well water and piped water, the improvement clubs, the schools and
  churches), Part III's property types and architectural styles, SPEAK's goals
  and priorities, both parts of the methodology, the bibliography and all 51
  endnotes. Pages 12 and 13 are full-page maps and carry no text. There is no
  appendix inventory. **32 address-level facts were found, 28 of them carrying a
  street number across 27 distinct number-and-street pairs**, all in the outer
  Sunset west of 37th Avenue. **20 resolve to a parcel**, on 19 distinct parcels,
  and **all 20 are published on 19 new pages**, every one under
  `san-francisco/sunset-parkside/`. **One conflict is stated** in a page's
  `unknowns` — the Lodge at 1300-1304 La Playa, which the text calls demolished
  and its own footnote says still stands — and **three construction dates
  disagree with the assessor**, in `building.completed_conflict`, unadjudicated.
  **Twelve findings stay unresolved**: five have no EAS record (1315 48th Avenue,
  4131 Kirkham Street, 2200 and 1534 and 1938 Great Highway — and three of those
  five are buildings the report itself calls extant, which is the caution above),
  two are printed ranges now split across parcels the record does not choose
  between (4329-4331 Kirkham Street, 1343-1353 48th Avenue), one is a
  condominium (1351 42nd Avenue, the Francis Scott Key School Annex), and four
  are the block-face rows the statement gives no numbers for. Never candidates,
  and so not recorded: eleven buildings located only by cross street, one cover
  photograph, and one address appearing only as a named person's home. What the
  pass taught, beyond the cautions above: **the natural way to write up an
  inventory-list finding is the one thing the design contract forbids.** "Picked
  out by a 2007 walking survey as a house predating…" is the `a survey records…`
  pattern the root AGENTS.md rules out, and it was written onto 129 pages across
  both this batch and the Parkside one before an audit caught it. A listing or
  designation *event* may be stated as an event — the North Beach pages already
  do — but an ordinary fact about a building must be stated as a fact, with the
  attribution left to the Sources footer. *Grep the descriptions you are about to
  publish for "survey", "statement" and "report" before rendering.* Coverage
  note: this document is read in full and nothing in it is outstanding. The
  Kelley & VerPlanck survey it accompanies — 511 DPR 523 A forms, 60 B forms and
  5 district forms — is a separate corpus and is not held here. The Sunset
  District Residential Builders statement on the same SF Planning page is
  untouched.)
- **Verified:** 2026-08-24 (Transit Center District: read all 95 pages — the
  74-page context statement, the DPR 523 D district record and the three
  appendix tables. **316 address-level facts across 171 distinct
  number-and-street combinations**, every one carrying a street number: 143 rows
  across the three inventory tables, 24 more parcels that appear only in the
  ratings table, and 52 from the narrative. **261 resolved to a parcel, 211 are
  on 123 pages** — 58 of them created by this run — and **50 were declined**,
  the largest group being 26 bare construction years the assessor already
  gives. **55 stay unresolved**: 35 have no EAS record at all (the addresses
  this part of downtown lost to the Transbay project and the towers of the
  2010s), 12 are condominium parcels today, 3 exist in EAS with no parcel to
  join to, 2 are on Hunt Street, which EAS does not hold, 2 are the Paramount at
  680 Mission Street, whose parcel's lowest number is the page of the parcel
  next door, and 1 is the pre-1909 number the report prints for John Parrott's
  1854 house on Rincon Hill — 620 Folsom Street is a live address on a 1922
  office building today, so the lookup matches cleanly and means nothing. **17 construction dates disagree with the assessor** and are stated
  unadjudicated in `building.completed_conflict`; **8 more disagreements the
  report has with itself** are in the pages' `unknowns`. Never candidates, and
  so not recorded: 10 parking-lot and vacant-parcel rows with no building and no
  date, the 42 rows the ratings table marks "(Demo)", four buildings the
  narrative gives only by corner, and four given a number but no date. What the
  pass taught, beyond the cautions above: **a survey of a redevelopment area
  records buildings that were about to be demolished, and some were** — the
  assessor's year built is the check, and where it postdates the survey the
  page must state both years rather than assert a demolition; and **two
  overlapping surveys do not fit in one page's survey panel**, which is why 57
  pages here carry this survey's listing on the timeline and its ratings
  nowhere. Coverage note: this document is read in full and nothing in it is
  outstanding. The DPR 523 A and B forms the survey produced are a separate
  corpus and are not held here.)

- **Verified:** 2026-08-25 (Showplace Square / Northeast Mission: read all six
  published files — the 130-page context statement of 22 October 2009 with its
  five appendix tables, the 34-page survey data table of May 2011, the two DPR
  523 D district records and the two keys, 226 pages of substance in all. The
  data table gives 633 rows on 607 parcels; the appendix tables give 403 rows
  on 230 parcels; the narrative names 61 distinct numbered addresses. **941
  findings on 510 distinct number-and-street combinations**: 605 construction,
  251 survey judgements, 56 alterations, 19 occupancies, 4 designations, 4
  events, 1 demolition and 1 site history. **823 resolved to a parcel and 576
  were published on 314 pages** — 252 of them created by this run — across
  `mission` (405 facts), `mission-bay` (76), `south-of-market` (60) and
  `potrero-hill` (35). 118 never reached a parcel: 47 are condominium
  addresses, 40 do not exist in EAS today, 18 are parcels the roll classes as
  condominiums, 9 are recorded ranges now split across parcels the record does
  not choose between, 2 join to no parcel and 2 are on streets EAS does not
  hold. 247 resolved findings were declined, almost all of them construction
  rows whose year merely repeats the assessor's and whose survey row names no
  occupant, architect or style. **63 conflicts are stated on pages** and 77
  construction dates disagree with the assessor and sit unadjudicated in
  `building.completed_conflict`; 5 of those are parcels the roll dates after
  2011, where the building the survey described is not the one standing.
  Never candidates, and so not recorded: the 76 rows with no construction date
  at all, parking lots, vacant lots, highway parcels and railroad rights of
  way, and the notes that are the surveyor's judgement rather than a fact about
  the building. This pass created the site's `mission-bay` directory, which the
  assessor's and EAS's analysis neighborhood gives to 69 of these parcels.
  What it taught, beyond the cautions above: **an Excel-printed PDF table
  cannot be read from `pdftotext -layout`** — the row boundaries are only in
  the content stream — and **`fetch` and `decide` must read a recorded range
  with the same code**, because when they disagreed every ranged building in
  the batch came back "not an active parcel" with its parcel never fetched.
  Coverage note: this document is read in full and nothing in it is
  outstanding. The DPR 523 A and B forms the survey produced are a separate
  corpus and are not held here.)

## The Sunset builders statement

A **thematic statement about builders**, not an area inventory: no appendix
table, no APNs, no survey results, no status codes. Everything address-level is
in the narrative and the pictures, in three seams:

- **Photograph captions** — chapter 5's nine building typologies (pp. 35–40)
  and chapter 8's fourteen architectural styles and design elements (pp. 84–100).
  Each caption is an address, a year, and usually a builder. This is the single
  most productive thing in the document and the easiest to skim past.
- **Builder biographies** (ch. 6, pp. 44–70) — the offices, sales offices and
  houses of the merchant builders, most of whom lived in the district they
  built. The builder table on pp. 68–70 gives active years and associated
  architects for 50 firms but no addresses; it produced no findings and is the
  key to reading the rest.
- **Model-home lists** (ch. 7, pp. 71–76) — 39 named model homes with an
  address and a month each: 20 Doelger, 12 Galli, 6 Rousseau, 1 Standard
  Building Company. The densest seam in the document.

Cautions specific to it:

- **The PDF text layer drops ordinal suffixes and wraps addresses across
  lines.** "1500 36 Avenue" and "1667 32nd" are the document's own printed
  text; "1507 and 1511 33rd Avenue", "2270 and 2274 29th Avenue" and "The
  Courtland, 1746, 35th Avenue" are single addresses split by a comma or a
  conjunction. A regex sweep alone misses about a dozen. Read the pages.
- **No 1909 renumbering anywhere in the district.** The Sunset was platted in
  1868 and built almost entirely after 1925, so every number in it is today's
  number. The one exception in this batch is 1321 Mason Street, a pre-1906 Nob
  Hill address inside the fire line, which cannot refer to a standing building
  and is not in EAS today.
- **EAS spells it `SAINT FRANCIS BLVD`**, not `ST FRANCIS`. The resolver needs
  `--alias "ST FRANCIS=SAINT FRANCIS"`.
- **A builder attributed by page layout is not attributed.** Several style and
  typology captions sit inside a builder's biography without naming him. The
  caption at 1451 31st Avenue was published without a builder for exactly this
  reason: placement is not a statement, and the builder's own recorded
  territory in the text did not clearly cover the block.
- **The statement disagrees with itself once**, on 1746 35th Avenue: 1941 in
  the model-home table, 1940 in the Colonial Revival caption. Stated on the
  page's `unknowns`, unadjudicated.
- **The builders' own houses are in scope and their buyers are not.** The
  document names six merchant builders' residences with directory date ranges,
  which the root AGENTS.md permits as individuals from the historical record.
  It also names the veterans who bought two Veterans' Welfare Board houses, the
  owners who commissioned four others, and the households of the 1940 census
  analysis. Those are private people and none of them reached a page.
- **The 2012 survey's own product is not in this document.** The survey
  results, the DPR 523 forms and the "Picturesque Period Revival Tracts"
  district that many of these pages already carry from `sf-historic-districts`
  are separate; this is the evaluative framework written ahead of them.

- **Verified:** 2026-08-25 (Sunset builders: read all 121 pages — the eleven
  chapters, every photograph caption, every footnote, the 50-firm builder table
  on pp. 68–70 and the bibliography. **158 findings, 143 published on 143
  pages**, 131 of them created by this run, across `sunset-parkside` (114
  facts), `west-of-twin-peaks` (11), `inner-sunset` (10) and six other
  directories with one or two each. 14 never reached a parcel, all of them the
  same way: the address does not exist in EAS today (5408 Geary, 44 and 1
  Sloat, 346 Santiago, 2194 30th, 1729 27th, 379 Yerba Buena, 1630 Ocean, 1399
  21st, 1545 34th, 1590 39th, 2161 Vicente, 1321 Mason), plus 550 Taraval,
  which EAS holds but cannot join to a parcel. One resolved finding was
  declined: 320 Judah Street already states its 1940 addition from the Inner
  Sunset statement's landmark record. **5 conflicts are stated on pages** and
  one construction date disagrees with the assessor — 320 Judah, dated 1932
  here and 1940 on the roll, which is the addition year. Four occupancy facts
  sit on parcels the roll dates after the fact (1500 Judah 1959, 948 Taraval
  1956, 200 Casitas 1953, 2049 Irving 1950); each says so in `unknowns` rather
  than pretending the building is the same one. Never candidates, and so not
  recorded: about twenty block-level references with no street number, and
  eight addresses that appear only as a private person's home. What it taught,
  beyond the cautions above: a page may already hold another statement's
  `historic_survey` panel, and the renderer keeps one — check the panel's
  `source` before writing or the neighbouring finding is destroyed silently.
  Coverage note: this document is read in full and nothing in it is
  outstanding. The 2012 survey results it was written to frame are a separate
  corpus and are not held here.)

## The PPIE and Marina district statement

A **district statement with no inventory** — no appendix table of properties,
no APNs, no survey results, no status codes. It has instead an **Appendix A
table of the people who built the district**, and that table is the densest
address-level thing in the document: nineteen developers, builders and
architects, each with a background paragraph and a "Known Examples" column
giving a year and a street number or a range. Read Appendix A first.

The other three seams, in descending order of yield:

- **Photograph captions**, §4.7 property types (pp. 35–41) and §4.8
  architectural styles (pp. 44–48). Each names a building or a row and states
  its type or its style. There are no years in them; the date that pins them is
  the district's own build-out, which the statement dates 1924–1940 (and
  1907–1940 for the blocks south of Chestnut Street that lay outside the
  fairgrounds).
- **§4.6, the second phase of development** (pp. 28–33) — the two public
  schools with their architects and years, the Marina Corporation's own
  principals' houses, the Safeway, and the district's first apartment building.
- **§1, the preface** (p. 2) — the six properties in the district already
  designated or already identified by another citywide statement: the Palace of
  Fine Arts, the Marina Branch Library, the SF Gas Light Company headquarters,
  the Moscone Recreation Center, the Presidio Theatre, and four post-war
  buildings from the Modern Architecture statement.

Cautions specific to it:

- **Appendix A is printed twice.** Campbell & Hooper, Hall & Hamill, William
  Staller and Edward A. Janssen each appear in full a second time on the last
  two pages of the table, same text, renumbered footnotes. Read past the
  repeat; it is not new material.
- **It contradicts itself four times**, all four stated on pages and none
  adjudicated: the Marina Branch Library is 1953 on p. 41 and 1954 on p. 43;
  2250 North Point Street is 1928 under Ebbets and 1929 under Irvine; the
  Sbarboro, Detjen & Jorgensen flats row on Francisco Street is 2225–2255 in
  the Figure 30 caption and 2229–2269 in Appendix A; and the Marina Safeway is
  11 Marina Boulevard on p. 2, 15 Marina Boulevard on p. 33 and 3372 Marina
  Boulevard on p. 40.
- **The two-column text layer interleaves facing captions.** `pdftotext
  -layout` splices one caption's street onto the other's numbers, so a regex
  sweep produces addresses that are not in the document. Read the captions in
  the layout. One of them is mangled at the source, not by the extraction:
  Figure 40 prints "1954-1956 through 1560-1562 Jefferson Street", where the
  high end has lost its leading 9.
- **The Marina district's civic parcels come off the roll as built 1900**,
  which is the roll's floor value rather than a construction date — Moscone
  Park, Marina Middle School and Claire Lilienthal School all carry it, and the
  statement itself warns on p. 40 that 1900 on the roll may stand for something
  earlier. Do not publish it as a disagreement about a year; say what is
  actually true, which is that the roll gives the parcel one year and the
  parcel holds buildings of several.
- **No 1909 renumbering anywhere in the district.** The fairground blocks were
  laid out from 1917 and the streets inside them — Avila, Alhambra, Capra,
  Casa, Cervantes, Mallorca, Prado, Retiro, Rico, Toledo — did not exist
  before. Only Chestnut, Lombard, Pierce and the north-south streets running
  down from them predate the fair, and every number in this batch resolved to
  today's number.
- **Condominium conversion takes out an eighth of the batch.** Thirteen of the
  109 findings land on parcels the roll classes as condominiums with zero lot
  area — 19, 21, 66 and 285 Mallorca Way, 19 Retiro Way, 14 Avila Street, 3314
  and 3353 Scott Street, 3515 Pierce Street, 2225 Beach Street, 2269 and 2255
  Francisco Street, 3256 Octavia Street. The Marina's 1920s flats buildings are
  exactly what gets converted, so expect this rate on any Marina-area source.
- **Three of its addresses no longer exist in EAS**: 1601 Bay Street (the
  Hennessey Field bleachers, which have no addressable point), 73 Rico Way (71
  and 77 exist, 73 does not) and 1541 Montgomery Street, Julius' Castle, where
  EAS stops at 1531 — a City Landmark this site cannot give a page to.
- **Three buildings it names are outside San Francisco**: the Holt Industries
  Pavilion at 605 Woodmont Avenue in Berkeley, the Central Tea Traders'
  Teahouse at 815 Belmont Avenue in Belmont, and the Victor Company Pavilion at
  1800 5th Avenue in San Rafael, all moved off the fairground after the fair.
- **The architects' biographies name buildings elsewhere in the city** — 414
  Mason Street, 975 Bush Street, 1755 Van Ness Avenue, 1541 Montgomery Street —
  and those are real findings on real pages a long way from the Marina.

- **Verified:** 2026-08-25 (PPIE and the Marina district: read all 73 pages —
  sections 1–7, every figure caption, every footnote, and the Appendix A table
  of developers, builders and architects, including its duplicated last two
  pages. **109 findings, 86 published on 86 pages**, 85 of them created by this
  run, across `marina` (84 facts), `nob-hill` (1) and `pacific-heights` (1). 21
  never reached a parcel: 13 condominiums, 5 rows whose printed numbers are now
  on different parcels, and 3 addresses EAS no longer holds. Two resolved
  findings were declined, both duplicates — 414 Mason Street already carries
  the Native Sons Building's 1911 date and Righetti & Headman's authorship from
  the Corbett Heights and Russian Hill statements, and the Francisco Street
  flats row reaches one parcel twice under the statement's two spellings of its
  range. **4 conflicts are stated on pages** and 13 construction dates disagree
  with the assessor, mostly by a year, which is the ordinary gap between a
  newspaper's contract notice and the roll's completion year. What it taught,
  beyond the cautions above: **a row is not a range.** A caption that says
  "3253 through 3259 Baker Street" or "the bungalows at 14-62 Avila Street"
  describes a row of separate buildings, and the resolver's range machinery —
  built for one building with a two-number address — expands it and then
  declines because the numbers are on different parcels. The rule this run
  settled on is to record only the two numbers the source actually prints, one
  finding each, because the numbers in between are an inference and this
  document twice proves the inference wrong: it calls 215-287 Avila Street
  *twelve* bungalows and 2122-2146 Bay Street *five*, spacings no enumeration
  would guess. Coverage note: this document is read in full and nothing in it
  is outstanding.)

**The Earthquake Shacks theme document is a typology guide, not an inventory.**
It is 43 pages on the 5,610 relief cottages the San Francisco Relief and Red
Cross Funds Corporation built in the 31 refugee camps of 1906–08, how they were
designed and costed, how they were sold to their occupants for two dollars a
month, and how 5,343 of them were dragged onto private lots when the camps
closed. There is **no appendix table, no APN and no status code anywhere in
it**, and its address-level yield is the handful of buildings that reached a
landmark case, a preservation campaign or a Planning eligibility determination
— nine numbered addresses in 43 pages.
- **Where the addresses are.** Three of them are the worked examples in the
  evaluation criteria (pp. 39–42), which are the best material in the document:
  each gives the shack type, what was altered, and the Department's eligibility
  finding under Criteria A/1 and C/3. The rest are in the preservation-history
  chapter (pp. 29–31) — the landmark case, a demolition appeal, and a rescue —
  plus one Bonus Plan house named in a footnote (p. 22).
- **Table 1 lists all 31 refugee camps and no camp resolves.** Each row gives
  the camp number, name, shelter type (tent, shack, barracks, model camp) and
  the four streets that bounded it — Lobos Square by Chestnut, Bay, Webster and
  Laguna, Franklin Square by 16th, 17th, Bryant and Hampshire, and so on. That
  is a boundary, not an address, and the parks it names are not addressed
  parcels here. If this repo ever documents the squares themselves, the table
  is where their camp histories are.
- **The follow-on list is the thing to go after.** The document describes a
  2016 reconnaissance survey run by SF Planning with Jane Cryan and Curbed.com
  that **authenticated 45 shack sites** and sorted them into ten altered types.
  That list is not printed here. Cryan's *Hope Chest*, the manuscript this
  document rests on, is unpublished and readable only at the SF History Center
  — a `needs-human` errand.
- **Its own preservation history is dense with a named advocate.** Jane Cryan
  founded the Society for the Preservation and Appreciation of San Francisco's
  1906 Refugee Shacks and is a public figure in the preservation record, but
  the document introduces her as the *tenant* of the landmarked cottage at 1227
  24th Avenue. The pages here carry the buildings and the designations and
  leave the tenancy out.
- **Planning's own parcel data corroborates it, which is unusual.** Two of the
  five parcels published from this document carry `survey_name` "REFUGEE SHACK"
  or "Refugee Shack" in `sf-planning`'s historic resource status, 1227 24th
  Avenue is an Article 10 Individual Landmark there, and 48 Peralta Avenue is
  coded C, "not a historical resource", exactly as the document's ineligibility
  finding says. A permit on 369 Valley Street calls the building "existing
  earthquake cottages" in its own words.
- **A citywide theme scatters its findings, and `--area-from-nhood` is not
  automatically right.** Six streets in six parts of the city, five of which
  the site had never published on — so the resolver's default of "the area of
  the nearest published page" is wrong for most of them, and
  `--area-from-nhood` fixed Valley Street (Noe Valley, not Glen Park) and
  Peralta Avenue (Bernal Heights, not the Mission). It was wrong for the sixth:
  the site files the 1200 block of 24th Avenue under `inner-sunset` while the
  analysis neighborhood is Sunset/Parkside, so 1227 would have been separated
  from 1234 next door. The switch is a per-finding judgement on a scattered
  batch, not a per-batch setting.
- **Verified:** 2026-08-27 (Earthquake Shacks: read all 43 pages — the historic
  context, Table 1's 31 camps, Table 2's shack types and costs, the typology
  and survey guide, the evaluation criteria with its three worked examples, and
  the bibliography. **11 findings, 5 published on 5 pages**, all five created by
  this run, across `bernal-heights` (2), `inner-sunset` (1), `noe-valley` (1)
  and `outer-richmond` (1). One resolved finding was declined as a duplicate:
  357 Union Street already carries its Bonus Plan origin from the North Beach
  statement, with the architects named, which is more than this document says.
  Five never reached a parcel: 2 condominiums (4329 and 4331 Kirkham Street,
  where the four rescued shacks stood — the lots were rebuilt in 2007 and the
  roll classes both as condominiums), 2 locations given without a street number
  (the 1300 block of Waller Street, the corner of Bay and Leavenworth) and 1
  address the city no longer holds (333 Peralta Avenue, where the 48 Peralta
  house stood until 1948). **1 conflict is stated on a page**: the roll dates
  369 Valley Street to 1900 and the document dates the joining of its two
  shacks to 1907. Coverage note: this document is read in full and nothing in
  it is outstanding; the 2016 survey's 45 authenticated sites are a separate
  list that is not in it.)

**The Neighborhood Commercial Buildings statement is a citywide thematic statement with no
inventory, and it is one of the densest of its kind read here.** 153 pages on the shops of
San Francisco's neighborhood corridors from 1865 to 1965 — how the corridors grew with the
streetcar lines, what a storefront was made of in each period, what the New Deal's
Modernization Credit Plan did to Main Street, and how to evaluate what survives. It has no
appendix table, no APNs and no per-property status codes; **99 numbered addresses in 153
pages** come out of its figure captions, its worked examples in the integrity sections, and
its landmark-designation recommendations. Nearly every one carries a build year, an
architect or builder, a style, or all three.
- **Where the addresses are.** Three seams, in ascending order of quality. The figure
  captions are the bulk of it and usually give a date and a style ("Two-story blonde brick
  building at 3743 Mission Street (1926)"). The **"Examples of Significance and Integrity
  Evaluations"** pages at the end of each period chapter are the best material — a
  paragraph per building, with the alteration history and an eligibility finding.
  The **preservation recommendations** (ch. 9) name the buildings Planning wants
  landmarked: 1035 Guerrero, 2700 Sutter and 1401 Lyon Street as rare intact pre-1906
  commercial buildings, 2080 Chestnut and 2756 Mission Street for unusual storefronts, and
  3231-3239 Balboa for Streamline Moderne and Art Deco.
- **Read the captions for the firms, not just the buildings.** A page on local suppliers
  lists six shopfront makers at their 1940s addresses, and the Sherry's liquor-store
  section gives five branded storefronts with two opening dates. Those are dated
  occupancies of named firms, which the privacy limits allow and which most statements
  never give.
- **Its dates are as often a remodel as a construction.** This is the trap specific to a
  storefront corpus: "constructed in 1936" in a caption may date the ceramic veneer on the
  front of a building the roll dates to 1924. Two findings had to be corrected after the
  publication review for exactly this — 2215 Irving Street and the Graysons store at
  160-170 West Portal Avenue, where a Gruen & Krummeck shopfront of about 1943 was first
  recorded as the building's construction. *Ask what the sentence dates before writing a
  year into `building.completed` or a conflict into `unknowns`.*
- **Five of its addresses are on parcels rebuilt since.** The roll dates the buildings at
  770 McAllister to 1974, 2750 19th Street to 2023, 1306 Fulton to 1989, 2034 Clement to
  2017 and 5620 Geary to 1994 — so the 1940s shopfront makers and the 1942 Sherry's store
  are not facts about the buildings those pages document, and all five were declined. The
  pages themselves were already seeded by then and stand as ordinary assessor-data pages.
- **It contradicts itself in five places**, all of them stated on the pages: the
  Streamline Moderne storefront is "2749-2756 Mission Street" in the integrity chapter and
  2756 Mission Street in the style chapter; a 1966 Safeway on Mission Street is captioned
  the "Marina Safeway", which is the 1959 store at 11-15 Marina Boulevard; the Wright
  remodel at 140 Maiden Lane is 1949 in a caption and 1948 in the text; the 3293 Mission
  Street remodel is 1938 in the text and c. 1935 in the caption above it; and it writes
  "3522 Geary Avenue" for a street the city calls Geary Boulevard.
- **Sixteen findings never reached a parcel, and the pattern in them is instructive.** Four
  are pre-1906 downtown photographs (322-324 Bush, 9 and 168 Montgomery) whose numbers EAS
  no longer holds — the 1909 renumbering and the fire between them. Six more are addresses
  the city has since dropped (826 Bush, 1222 Divisadero, 1124 Market, 1660 California, 140
  Van Ness, 332 Brannan), three are rows printed as ranges across several parcels today
  (17-55 Osgood Place, 11-15 Marina Boulevard, 230-244 West Portal Avenue), two are
  condominiums, and one is "2501 Shore Boulevard", a street the city has never had.
- **`--area-from-nhood` is wrong for this batch**, which is the mirror image of the
  earthquake shacks run. Its addresses fall on corridors the site has already settled —
  Mission Street, Fillmore, Chestnut, Geary, Polk — and the analysis neighborhood would
  have scattered them into directories this repo does not use (`portola`,
  `lone-mountain-usf`, `financial-district-south-beach`) and split Mission Street between
  `mission` and `bernal-heights`. Proximity is the right rule where the street is settled.
- **Verified:** 2026-08-27 (Neighborhood Commercial Buildings: read all 153 pages — the
  three period chapters with their storefront-component sections and evaluative frameworks,
  the signage chapter, the 1970s-2000s trends chapter, the recommendations and the
  bibliography. **99 findings, 76 published on 75 pages**, 62 of them created by this run,
  across 21 neighborhood directories with `mission` (22 facts), `pacific-heights` (7) and
  `west-of-twin-peaks` (6) at the head. Seven resolved findings were declined: five for
  parcels rebuilt since the source, and two as duplicates — 1687 Market Street already
  carries its 1925 construction from the Market & Octavia statement with the architects
  named, and 401 Castro Street already carries Landmark No. 264 and the Eureka Valley
  statement's panel. **8 conflicts are stated on pages and 5 construction dates disagree
  with the assessor.** What it taught, beyond the cautions above: on a storefront corpus
  the date in a caption belongs to whatever the caption is describing, which is as often a
  shopfront as a building, and the resolver cannot tell the difference — that judgement is
  the extractor's. Coverage note: this document is read in full and nothing in it is
  outstanding.)


**The Large Apartment Buildings statement is a citywide thematic statement with no
inventory, and its yield is dense but its parcels are the least page-able of any statement
read here.** 92 pages on the multi-family buildings that are either over four storeys or
sit on a parcel more than 150 feet wide or deep, from the two known survivors of 1906 to
the 1978 rezoning that ended the type. No appendix table, no APNs, no per-property status
codes; **89 numbered addresses in 92 pages**, and because the subject is the buildings
themselves, nearly every one carries an architect, a build year or both.
- **Where the addresses are.** Three seams. The **figure captions** are the bulk and are
  unusually complete — architect and year almost every time. The **narrative type
  examples** add the reason the building is being pointed at, and that reason is the fact
  worth publishing: the garage doors along Clayton Street, the porte cochere at 2006
  Washington, the nineteen and a half feet of street frontage at 566 Vallejo. The **worked
  examples at the end of each of the five evaluation-criteria sections** carry an explicit
  eligibility finding, and are the best material in the document.
- **This is the trap that defines this corpus: large apartment buildings are
  condominiums now.** 10 of 17 unresolved findings are parcels the 2025 roll classes as
  condominiums, and a further 11 parcels resolved in EAS and the parcel map but are
  flagged out of the assessor's secured roll with no roll row in any year, so
  `seed_pages.py` has nothing to build a page from and skips them — the St. Regis
  Apartments (1925 Gough), 2872-2888 Jackson, 2000 and 2006 Washington, 2298 Pacific and
  1100 Union among them. **Between the two, 30 of 89 findings could not reach a page for
  reasons of ownership structure alone.** Expect this on any statement whose subject is
  large multi-unit housing, and do not read it as a resolution failure: the addresses are
  right, the buildings are standing, the city just does not assess them as one parcel any
  more.
- **The one Article 10 landmark it names cannot be placed.** The Chambord Apartments,
  which the statement gives as 1289 Sacramento Street and calls the only Article 10 City
  Landmark among the city's large apartment buildings, **has no EAS record at that
  number** — the odd side of that block runs 1275 and then 1315, and neither parcel's roll
  row fits (1275 is a one-storey commercial building of 1962, 1315 a three-storey building
  of 1907). Whatever address the city holds the Chambord under, it is not the one the
  statement prints. Left unresolved.
- **Neither filing rule is right for this batch, and the split is roughly even.** Its
  addresses cluster on Pacific Heights, Russian Hill and Nob Hill — corridors the site has
  partly settled and partly not — so proximity and `--area-from-nhood` disagreed on 18 of
  72 resolved findings and each was wrong about half the time. `--area-from-nhood` is the
  better base here (it fixed Pacific Avenue, where proximity would have split one
  continuous run of Pacific Heights buildings between `russian-hill` and `pacific-heights`,
  and it fixed 1000 Green Street out of `chinatown` and 655 Kansas Street out of
  `mission-bay`), but five findings had to be put back by hand: 1369 Hyde Street to
  `nob-hill` next to the site's 1438, 1349 Clayton Street to `corbett-heights` in a settled
  run of eighteen pages, and 1750 and 1940 Vallejo Street to `pacific-heights` beside the
  site's 1730 rather than into `marina`. **Read the source's own neighborhood attributions
  — this one states them constantly, and they were right every time the two rules
  disagreed.**
- **The assessor's analysis neighborhood is sometimes a directory this site does not
  have.** 255 Woodside Avenue comes back "Twin Peaks", which is not one of the site's 40
  area directories; it went to `west-of-twin-peaks`, the directory the site uses for the
  Forest Hill streets immediately above it. Check the resolver's area against
  `san-francisco/*/` before seeding — the manifest will happily name a directory that does
  not exist.
- **EAS holds a directional inside the address string, not as a street type.** 75 Buena
  Vista Avenue East is `street_name` BUENA VISTA, `street_type` **AVE**, `address`
  "75 BUENA VISTA AVE EAST". A finding written with `street_type` "AVE E" fails the lookup
  and comes back as a street the city does not have. Record the plain type.
- **It contradicts itself in six places.** 2000 Washington Street is 1922 in the text and
  1925 in the caption on the same page; the Tamalpais Apartments are 1923 in the text while
  the caption of their garage says the garage went up "four years after" it, in 1929;
  Diamond Heights Village is 1974 in the text and 1972 in a caption; Summit Tower at 999
  Green Street is 1963 while "The Summit" elsewhere is 1961 and credited to Tibor Fesces of
  Neill Smith Architects for Joseph Eichler; and it writes "Pacific Street" three times for
  a street the city calls Pacific Avenue. The street-name slips are facts about the
  document, not about the buildings, and were recorded on the findings and kept off the
  pages.
- **Two of its buildings already carried a neighbouring statement's facts, and one
  disagreement had to be stated rather than published.** 1201 Greenwich Street already had
  the Tamalpais Apartments name, C. A. Meussdorffer and a completion of 1922-1923 from the
  Russian Hill statement, so this statement's bare "1923, designed by Meussdorffer" was
  declined as a duplicate and only its 1929 garage published. 2135 Sacramento Street is the
  harder case: the Russian Hill statement names Meussdorffer as the architect of the
  Lafayette Apartments and calls it Classical Revival, while this statement says the
  architect is unknown and the style Beaux-Arts. Both readings are on the page's
  `unknowns`, unadjudicated. 1400 Geary Boulevard is a third: Brutalist in the 2009
  Japantown survey, Late Modern here.
- **A large development with no street number is the single biggest category of loss, and
  it is not counted anywhere.** Parkmerced, Stonestown, Golden Gateway, Diamond Heights
  Village, Kirkham Heights, Mount Sutro Apartments, Sunset Towers, the Terraced Garden
  Apartments, Fontana Towers, Holly Courts, Potrero Terrace, Sunnydale, Valencia Gardens,
  Westside Courts, Friendship Village, Banneker Homes and Buchanan Street Apartments are
  all named, dated and credited, and none of them carries a number. So are the four Albert
  H. Larsen buildings of 1927 on the south side of the 2000-block of California Street.
  These never become findings, because a finding needs an address — but they are the
  document's best-documented buildings, and a run that only counts numbered addresses will
  under-report what is in here.
- **Verified:** 2026-08-28 (Large Apartment Buildings: read all 92 pages — the preface,
  contributors and methodology, the five historic context chapters, the architectural
  characteristics chapter with its building forms and features, the nine architectural
  style sections, the five evaluation-criteria frameworks with their worked examples, and
  the bibliography. **89 findings, 58 published on 52 pages**, 44 of them created by this
  run, across 15 neighborhood directories with `pacific-heights` (26 facts on 23 pages),
  `nob-hill` (8) and `presidio-heights` (4) at the head. Fourteen resolved findings were
  declined: thirteen for parcels off the assessor's secured roll that cannot carry a page,
  and one as a duplicate of what the Russian Hill statement already put on 1201 Greenwich
  Street. Seventeen never reached a parcel: 10 condominiums, 4 ranges now split across
  several parcels (1320-1360 Lombard, 1201-1241 Funston / 1200-1240 14th Avenue, 1925-1955
  Jackson), and 3 addresses EAS no longer holds (1289 Sacramento, 1011 Greenwich, and
  1925-1955 Jackson's low number). **2 conflicts are stated on pages and 5 construction
  dates disagree with the assessor**; two more date disagreements were suppressed because
  the roll year was 1900, which is the assessor's floor and not a claim about a year — the
  Lafayette Apartments and the John F. Kennedy Towers both come off the roll that way.
  Coverage note: this document is read in full and nothing in it is outstanding; it says
  outright that no full survey of large apartment buildings was undertaken and no
  building-specific research was done, so there is no companion inventory to mine.)


**The Flats and Small Apartment Buildings statement is the companion volume to Large Apartment
Buildings, and it is a figure-caption corpus almost entirely.** 98 pages by ICF on the two- and
three-unit flats and neighbourhood-scaled apartment buildings that are the most common multiple-unit
dwellings in the city, from the close of reconstruction in 1915 to the 1978 rezoning. No inventory
table, no APNs, no status codes; **72 numbered addresses in 98 pages**, of which **70 come from the
55 figure captions** and two from the narrative. Each caption gives a building, a year, and the
formal or stylistic point it is there to illustrate — which is the fact worth publishing.
- **Read the List of Figures first.** It runs four pages at the front and reproduces every caption
  in full, address and year included. It is effectively the document's index of addressed examples,
  and reading it before the body tells you the size and shape of the harvest in two minutes.
- **Appendix A is a builders list with no addresses.** Eleven firms — Allen & Co., Campbell &
  Hooper, Detjen Sbarboro & Jorgensen, Henry Doelger Building Inc., R. F. Galli Builder Inc., Hall &
  Hamill, Heyman Brothers, Hind Company, Meyer Brothers, Ring Brothers, Rousseau & Company — and
  nothing to resolve. The evaluation-criteria chapter (Section G) names no buildings either. Both
  can be read quickly.
- **This corpus loses more to condominium conversion than any other read here: 13 of its 19
  unresolved findings are condominium parcels.** Small multiple-unit buildings are exactly the stock
  the city converted, so the very subject of the statement is the thing the directory contract
  cannot give a page. Together with the Large Apartment Buildings statement's 10 condominiums and 11
  parcels off the secured roll, the two companion volumes lost 49 of 161 findings to ownership
  structure. **Budget for it on any multi-family theme, and do not read it as a resolution
  failure.**
- **Its captions describe pairs, and a pair is two findings.** "3764–3766 and 3760 Fillmore
  Street", "485 and 495 Liberty Street", "1370 and 1360 Washington Street", "354–356 and 358–360
  Arguello Boulevard": each is two buildings, several of them with a range address of their own.
  Record each printed number as its own finding and let the resolver take the ranges — the "a row of
  buildings is not a range" rule applies, and one half of a pair routinely resolves while the other
  is a condominium or is now split across parcels.
- **It prints three street names the city does not have.** "485 Warren Street" (the city has Warren
  Drive and no Warren Street), "2525–2527 Lyon Avenue" (Lyon Street), and "Golden Gave Avenue" for
  Golden Gate Avenue, twice. All three are unambiguous once checked against EAS, so the findings
  carry the source's words in `address_as_written` and the city's in `street_name`/`street_type`,
  with the discrepancy in `conflict`. The street-name slips stayed off the pages: they are facts
  about the document, not about the buildings.
- **It disagrees with its neighbours, and one of those disagreements is worth the page.** 2056–2058
  Jefferson Street is a 1937 Richard Neutra building here (the roll agrees) and "post-war design" in
  the PPIE and Marina District statement — both readings are now on the page. 3321–3323 Scott Street
  is 1923 here, 1925 in the PPIE statement and 1924 on the roll, and its `completed_conflict` was
  rewritten to name all three. And 3563 and 3565 Mission Street carry **the same pair of years the
  other way round** from the roll — the source says "built 1918 and 1916, respectively", the roll
  says 1916 and 1918 — which looks like a reversed "respectively" but is not something to
  adjudicate.
- **Nine of its 53 resolved parcels already carried another statement's work**, and two findings had
  to be reworded and one declined outright rather than repeat it: 3665 Scott Street already holds
  the PPIE statement's Art Deco survey panel with a fuller description, and the renderer holds one
  survey panel per page. 281–283 Telegraph Hill Boulevard already credited Gardner Dailey, 380–384
  Chestnut Street already credited Paul F. DeMartini, and 1571 Ninth Avenue already credited Harold
  C. Dow — in each case this statement's contribution is the style and the type, not the architect.
  **On a citywide theme that overlaps a dozen neighbourhood statements, read the target page before
  writing the fact.**
- **Its best-credited buildings have no street numbers.** Sixteen captions locate a building by
  block or street instead — Henry Doelger's Seal Rock Drive flats, James J. Coyle's pair on Franklin
  Street north of Filbert, Rousseau & Company's Turk Street penthouse duplexes, Merrill Jew's Duncan
  Street duplexes for Elm Associates, the Loyola Terrace and Toledo Way rows. None can become a
  finding. Two more addresses appear only inside footnotes as the subjects of Planning case files
  rather than as claims the statement makes — 3768-70 Fillmore Street and 325-329 Lombard Street,
  the latter placed against the sentence about Gardner Dailey's Telegraph Hill flats but never named
  as one. **Left alone: footnote adjacency is not an attribution.**
- **Privacy took real work here.** The document names a Black schoolteacher who was discriminated
  against by landlords, in a figure caption; it names Gardner Dailey's wife and says the two lived in
  his Telegraph Hill duplex; and it titles the Neutra building after its two original owners. The
  architects are published, the tenancy and the owner-derived building name are not.
- **Verified:** 2026-08-28 (Flats and Small Apartment Buildings: read all 98 pages — the preface,
  preparers, introduction and methodology with its study-period justification; the three
  historic-context chapters including the sections on the speculative development model, the
  penthouse duplex, and racial discrimination and housing access; the architectural characteristics
  chapter with its six building forms, its building features and its fourteen styles; the evaluation
  criteria; the bibliography; and Appendix A. **72 findings, 52 published on 52 pages**, 42 of them
  created by this run, across 18 neighborhood directories with `marina` (10 facts), `inner-sunset`
  (4), `nob-hill` (4) and `russian-hill` (4) at the head. One resolved finding was declined as a
  duplicate of the PPIE statement's survey panel on 3665 Scott Street. Nineteen never reached a
  parcel: 13 condominiums, 3 ranges now split across parcels (1928-1930 Vallejo, 358-360 Arguello,
  2154-2160 Taylor) and 3 addresses EAS no longer holds (2346 Golden Gate, 431-434 Crestmont, 2883
  Turk). **1 conflict is stated on a page and 4 construction dates disagree with the assessor.**
  Coverage note: this document is read in full and nothing in it is outstanding; it states that no
  in-person field survey was done — the reconnaissance was Google Street View during the COVID-19
  pandemic — and there is no companion inventory.)

### The unreinforced masonry survey

**What it is.** A 724-page citywide survey, the oldest document in this
register: adopted 1991 for a November 1990 report, prepared by the Landmarks
Preservation Advisory Board under a National Historic Preservation Fund grant,
after the Loma Prieta earthquake put the city's brick bearing-wall stock on the
agenda. It is not one neighbourhood's statement — it covers the whole city in
eleven study areas, and its subject is a construction technology rather than an
architectural period, so its buildings are scattered from Seacliff to Bayview.

**It is two documents, and only one of them was read by this pass.**

- **The Historic Resources Inventory forms** (PDF pages 184–717, two pages
  each, 200 of them). This is the seam. Each is a State of California DPR form
  giving a historic name, a street address with a cross-corridor bearing, the
  assessor's parcel outright, a construction date, an architect and often a
  builder, plus a Heritage rating and a National Register status code. Read in
  full by this pass.
- **The appendix table, "UMBs and Historic Ratings by Study Area"** (51 PDF
  pages interleaved between the forms — not 45 — carrying 1,902 readable rows).
  Street number, street, prototype letter, block, lot, year, and eight columns
  of rating codes keyed on PDF pages 159–163. Read in full by the
  `umb-survey-ratings` batch. The document is now finished.

**Cautions this document earned.**

- **A scanned fixed-column table is a 2-D object; read it from the word
  boxes, not from lines of text.** `pdftotext -layout` on the appendix dropped
  740 rows outright and mangled more, because the scan loses a different column
  on nearly every page — page 221 lost every Block, page 169 lost the street
  name on a dozen rows, page 273 lost half of every year, pages 367 and 419
  lost the street numbers. Reconstructing rows and columns from
  `pdftotext -bbox-layout` word coordinates — cluster by y, assign by x against
  the page's own header row — took the yield from 1,179 rows to 1,902.
  **Anchor the column template on YEAR**, whose header survives the scan
  where `Block` and `Lot` come through as `iloti` and `I .ot`.
- **Do not require every column to be present.** The first parser demanded a
  four-digit block and threw away 200 good rows on pages where the Block column
  simply did not survive. A row that still names a building is a good row; let
  the per-field checks decide what each column can be used for.
- **The scan confuses classes of letters, not single letters** — B/H/E/fi,
  M/H, U/D/O, W/K/i, N/K, 1/I/l — so `BUSE`, `BOSH`, `BDSH` and `6USE` are all
  Bush, and edit distance against 2,064 EAS street names is not safe on its own.
  **The printed block is what makes it safe:** the parcels on a block sit on a
  handful of streets, so the block supplies the candidate set and the damaged
  letters only choose within it. 1,637 of 1,888 street names were recovered that
  way; where the name was gone past reading, the block's own address ranges
  decided (460 on block 0270 can only be Bush). Fourteen rows resisted all of it
  and six of those got a hand-checked alias with its reason; eight are recorded
  unresolved.
- **Two of this table's streets have since been renamed, and the block is what
  catches them.** ARMY is Cesar Chavez Street (renamed 1995) and MONROE is
  Dashiell Hammett Street — block 4324 carries Cesar Chavez, and parcel 0272025
  is Dashiell Hammett 20–20 against a printed "20 MONROE". A renaming looks
  exactly like an OCR failure until the block is consulted.
- **An ordinal street with no street type resolves to the Avenue.** The table
  never prints a street type, and EAS holds both a Sixth Street and a Sixth
  Avenue; without a type the join put seven SoMa buildings in the Richmond,
  forty blocks away. **Set `street_type` from the printed block's own parcels**
  before resolving — it fixed all but four, and those four were decided by hand
  from the block's neighbourhood. This is the single largest source of silent
  error in a table of numbered streets.
- **The scan splits a street number in two.** "430 2 3RD" is 4302 Third Street,
  not 2 Third Avenue. Leading numeric tokens belong to the number.

- **The appendix table's YEAR column is the assessor's, and the key says so:**
  "the year of construction according to the Assessor's Records. It is not
  necessarily accurate." Publishing it as a construction date would restate the
  roll; publishing it as a disagreement would invent one. The **inventory
  forms' field 16 is different** — its sources line cites Crocker-Langley and
  Polk directories, the *Daily Pacific Builder*, *Architect and Engineer* and
  *San Francisco Chronicle* dates — and that is a claim of the survey's own.
- **The OCR is a 1990 typescript photographed by the Internet Archive, and it
  eats letters, not digits.** Architect names came through as `Mever` for
  Meyer, `Collev` for Colley, `Riqhptti` for Righetti, `Hiadik` for Hladik,
  `Buqbee` for Bugbee, `Lansburoh` for Lansburgh, `Larsgn` for Larsen,
  `Schnai tt arhpj^` for Schnaittacher. Every one of those is recoverable; a
  dozen are not, and those were left out of the page and kept in the finding's
  `extra.architect_as_printed`. **Where a name cannot be read with confidence,
  the page gets no architect** — a wrong attribution is worse than a missing
  one.
- **The check that makes the OCR safe is the printed block and lot.** Every
  form states the parcel, so the resolution can be tested against it rather
  than trusted: 147 of the 167 resolved parcels matched the printed block and
  lot exactly. Of the twenty that did not, sixteen are re-lottings since 1990
  (same block, different lot) and four are block digits the scan lost — 849–853
  Valencia printed as block 5996 for 3596 and 3771 Mission as 3719 for 5719,
  both with the lot matching exactly, both a 3/5 confusion. **On a scanned
  survey that prints its own parcel, compare the resolution to it and read
  every disagreement; the ones that are not OCR are re-lottings, and the
  pattern tells them apart.**
- **The forms name the 1990 owner in field 11, and 1990 tenants in field 2.**
  Field 11 was never extracted. Field 2 ("Common or Current Name") was
  extracted for the record and **not published** — a business that occupied the
  building 36 years ago is not the building. The builder line also carries an
  "Owner" label often enough to matter: seven forms name an owner-builder there
  (D. J. Clancy, McKillop Brothers, J. Sockolov, Richard Rountree, P. A.
  MacDonald, Franchino Ginotti), and all seven were dropped at extraction.
- **A historic name is a building fact; a 1990 tenancy is not.** The forms' own
  field 1 is in name-index order — "Hopkins. Timothy. Warehouses", "Stone.
  Marie. Apartment Buildng" — and was written to the page in natural order as
  `building.former_name`, except where field 2 repeats it and the building is
  still called that (the two Christian Science churches, Sacred Heart Church,
  Saint Rose Academy, the two St. Paul's schools), where it is
  `building.name`. Generic entries — "Apartment Building", "Garage",
  "Warehouse", "Commercial Building" — are property types, not names, and were
  not published as either.
- **This survey's buildings are the ones most likely to be gone.** It inventoried
  a demolition-and-retrofit programme, and seven of its parcels now carry
  buildings the assessor dates 1992, 2001, 2005, 2008, 2011 and 2022. Those
  findings resolve cleanly and were **declined at publication**: an architect
  and an Edwardian date on a 2022 building would be a confident falsehood.
  *On a seismic-hazard survey, compare the roll year to the surveyed year on
  every finding, and treat a roll year decades later as a replacement rather
  than a disagreement.*
- **A roll year of 1900 is still the floor, not a date** — 2470 California,
  3700 Geary, 1336 Grove and 1676 Newcomb all come off the roll at 1900 against
  surveyed years of 1886, 1893, 1894 and 1911. None was written as a conflict.
- **Two forms describe the same building.** 3400 16th Street, the California Fig
  Syrup Company building, is inventoried twice (PDF pages 440 and 546) with
  identical content — the document files it under both Study Area 10 and the
  outlying areas. Group by parcel before publishing.
- **Twenty-two of the 159 published pages already carried a neighbouring
  statement's `historic_survey` panel** and the renderer holds one, so on those
  the survey's contribution is the At a glance rows only. Its facts corroborated
  what was already there in five cases and corrected one: 149 Bluxome Street
  carried `J.R. Torrener, N.Y. Arch. 1914`, this scan's own OCR of an architect
  the neighbouring 157 Bluxome page prints correctly as J. R. Torrance. **When a
  second reading of the same source lands on a page, the disagreement between
  the two is worth more than either.**
- **It disagrees with a sibling statement about a name.** 557–561 Castro Street
  is the Hecker Garage in the 2017 Eureka Valley statement and the Meeker Garage
  here, with the design credited to Charles V. Hecker. Both are on the page's
  `unknowns`; neither was adjudicated.
- **Verified:** 2026-08-29 (Unreinforced masonry survey, appendix table: read all
  **51 pages** of "UMBs and Historic Ratings by Study Area" — every row of all
  eleven study areas, from Downtown (347 rows) and NoMa/Civic Center (310) to the
  Waterfront (33). **1,902 rows extracted, 1,507 resolved to a parcel, 1,452
  published on 1,435 pages**, 1,019 of them created by this run, across 41
  neighborhood directories with `tenderloin` (242 pages), `nob-hill` (212),
  `chinatown` (166), `financial-district` (161) and `south-of-market` (135) at
  the head. 1,097 rows carry a San Francisco Heritage rating, 325 place the
  building in a historic district, 295 carry a 1976 citywide survey rating and 37
  mark a designated City Landmark. **The assessor's YEAR column was recorded as
  check material on 1,882 rows and published nowhere.** 55 resolved findings were
  declined: 46 parcels whose 2025 roll year is 1991 or later, so the unreinforced
  masonry building the survey listed is not the building standing there, and 9
  whose parcel the seeder would not seed. 395 rows are unresolved — 297 addresses
  EAS no longer holds, 85 condominium parcels, 8 whose street the scan destroyed
  or which name a street EAS does not have (Anthony, Tenny), and 5 where the
  printed parcel and the printed address point at different buildings. The
  printed block and lot were tested against every resolution: **887 exact, 96
  re-lotted since 1990, 16 on another block** — eleven of those sixteen a single
  lost scan digit with the lot matching exactly (five Eddy Street rows all lost
  the leading 3 of block 33x), two lettered sub-blocks, four genuinely
  irreconcilable and left unresolved.)
- **Verified:** 2026-08-28 (Unreinforced masonry survey, inventory forms: read all 724 pages —
  the introduction and its fifteen building prototypes, the eleven study-area
  histories and registration requirements, the goals and applicable-regulations
  chapter, the bibliography, the key to the appendices, and **all 200 Historic
  Resources Inventory forms**. **200 findings, 159 published on 159 pages**, 98
  of them created by this run, across 26 neighborhood directories with `mission`
  (38 facts), `pacific-heights` (34), `nob-hill` (14) and `chinatown` (12) at
  the head. 133 forms name an architect and 104 of those reached a page; 23 name
  a builder or contractor; 136 give a historic building name. **4 conflicts are
  stated on a page and 39 construction dates disagree with the assessor.** Eight
  resolved findings were declined: seven parcels whose roll year shows the
  surveyed building has been replaced, and 1901 California Street, whose parcel
  0649001 has no row on the 2025 secured roll and so cannot become a page — the
  1919 Show Apartment Building by Andrew H. Knoll is recorded in the findings
  file and nowhere on the site. Thirty-three never reached a parcel: 15
  condominiums, 13 addresses EAS no longer holds, 4 ranges now split across
  parcels, and 815 Buena Vista West, which EAS does not hold as a street at all.
  Coverage note (superseded: the ratings table is read, as `umb-survey-ratings`; see its own `Verified:` line — this note's queue entry was stale when a 2026-11-04 run picked it): the appendix ratings table was not read in this pass — 45 PDF pages,
  roughly 1,600 rows of street number, street, block, lot and rating codes
  across all eleven study areas, with its key on PDF pages 158–163. That is the
  next batch, and it is the larger half of the document by rows and the smaller
  half by information: its year column is the assessor's, so what it adds beyond
  the forms is UMB status and the 1990 rating stack.)

**The New Deal statement is a citywide thematic statement with no appendix
inventory, and almost everything it pins to a street number is civic.** 244 pages
on what the CWA, SERA, WPA, PWA, USHA and the federal art programmes built in San
Francisco between 1933 and 1943 — schools, playgrounds, libraries, firehouses,
parks, public housing and murals. **126 distinct numbered addresses in 244 pages**,
and they sit in three places, in ascending order of quality.
- **The thirteen project tables are the bulk of it** and the only place most
  projects appear: WPA street, bridge-approach, Parks Commission, Recreation
  Commission, building and infrastructure projects; PWA school, federal and city
  buildings; PWAP, SERA, FAP and Treasury Section art projects. Each row is a
  facility name, an address and a scope of work. `pdftotext -layout` reads them
  cleanly, but the *reflowed* (non-layout) text is what a regular-expression scan
  should run over, because the layout form breaks a wrapped address across two
  lines ("Bay View Park, 1001 / Leconte Avenue") and the reflow joins it. Read
  both.
- **A project table has no dates in it, and that is the trap this document
  sets.** Its rows carry a WPA project number, not a year, so a table row is a
  *dated fact only to the span of the agency*. Fifty-nine findings in this batch
  were first written with a year that the document does not state anywhere, and
  every one had to be corrected to `1935–1941` before publication. See the
  cross-cutting note in [../LESSONS.md](../LESSONS.md).
- **The per-building narratives are the good material.** Every PWA school, the
  three federal buildings and the five housing projects get one to three pages
  with the architects named, the phases dated and the cost given: Marina Junior
  High School by George W. Kelham, John Bakewell Jr. and William P. Day
  (academic building 1935, shops and heating plant 1937, auditorium 1939);
  Abraham Lincoln High School by Timothy Pflueger with three assisting
  architects, dedicated 22 September 1940; the U.S. Mint by the Office of the
  Supervising Architect under Gilbert Stanley Underwood, built by Clinton
  Construction Co. from August 1935 to March 1937.
- **The registration and recommendation lists at the back are per-address and
  dated by adoption.** PDF pages 223 and 225 list the National Register and city
  landmark properties with their addresses and landmark numbers; pages 230–231
  list the properties the authors recommend for landmark designation. Sixteen of
  those recommendations are published here as a dated 2023 fact.
- **A large share of what it names is one parcel.** Golden Gate Park is APN
  1700001, so Kezar Stadium, the Strybing Arboretum, the Beach Chalet and the
  Police Training Academy at 6101 Fulton Street all resolve to the same page —
  and the Bernal Heights branch library and the Bernal Recreation Center share
  APN 5707027, as the Sunshine School's two addresses share 4273008. **Key the
  write on the APN, not the path**; four findings had to be moved after the
  publication pass. The parcel-level facts read perfectly well together once
  they are there, because each description names its own building.
- **Its parks and playgrounds resolve worse than anything read here so far.**
  Twenty-six of the thirty-seven unresolved findings are addresses EAS no longer
  holds, and most of those are the city's own: McLaren Park at 100 John F.
  Shelley Drive, Lombard Park at 2299 Hyde Street, the Chinese Playground at 830
  Sacramento Street, the Dupont tennis courts at 336 31st Avenue. A civic
  address the city itself printed in 1990s-era documents is not necessarily an
  address the city's registry still carries.
- **It contradicts itself on five addresses**, three of them published as
  disagreements: the Sunshine School is 2728 Bryant Street in the narrative and
  1325 Florida Street in the landmark list; Glen Park Elementary is 151 Lippard
  Street in the project table and 151 Lippard Avenue in the recommendations;
  James Denman is 241 Oneida Street and also "the southeast corner of Oneida and
  Delano avenues". The other two are unresolved on both readings — the Public
  Welfare Building at 355 and 335 Fell Street, and Woods Hall Annex at 55 Laguna
  Street and 215 Haight Street.
- **Its artists are a category the other statements do not have.** Twenty-six
  Coit Tower murals, the Aquatic Park bathhouse programme, the George Washington
  High School cycle, the Beach Chalet, the Mothers Building, Toland Hall. These
  are creators of works, the same class as an architect, and they are named on
  pages with their works and dates. The people the document names who are *not*
  publishable are the relief workers, applicants and tenants, and it names many.
- **`--area-from-nhood` is right for a third of this batch and wrong for the
  rest**, which is what a citywide civic corpus does. It correctly moves
  Potrero Hill's playgrounds and schools out of `mission-bay`, the Portola's out
  of `bayview-hunters-point`, Westside Courts into `japantown`, the zoo and
  Harding Park into `lakeshore`, and the Palace of Fine Arts into `marina` — but
  it also files 200 Powell Street under `financial-district-south-beach` and
  Golden Gate Park under a `golden-gate-park` directory this repo does not have.
  Eleven paths were corrected by hand, each with the reason in
  `resolution.method`; the run took the analysis neighborhood only where the
  site already has that directory.
- Al Williams, Christopher VerPlanck, Tim Kelley and San Francisco Planning
  Department staff, *African American Citywide Historic Context Statement*, San
  Francisco Planning Department, adopted February 21, 2024 (321 pp.), source id
  `african-american-hcs`. Served from the same M-Files vault; the `SharedLinks`
  URL in issue #62 is the citable form and the REST content path built from its
  `accesskey` is the one that returns the PDF. Born-digital from Word, so
  `pdftotext -layout` gives clean text and there is no OCR risk anywhere in it.
  What the document is like:
  - **No inventory table, no APNs, and its only two tables list people and
    organisations without addresses.** Everything address-level is in the
    narrative, in the per-chapter *Remaining Properties* and *Commemorative
    Sites* lists, and in two lists at the back — the properties recommended for
    landmark or register designation (pp. 277–278) and the candidates for a
    historic plaque (pp. 280–281). Those four seams carry most of the yield and
    they repeat the narrative's addresses, so read the narrative first and treat
    the lists as the index.
  - **Half of what it names is gone, and the document says so.** It marks each
    address *remaining*, *existing* or *non-extant*, and the marking is
    reliable: the 1906 fire took the nineteenth-century enclave beside
    Chinatown and the Redevelopment Agency took most of what the Fillmore built
    after it. 50 of this batch's 64 unresolved findings are addresses EAS no
    longer holds, nearly all of them in the Western Addition. **A non-extant
    address is still worth extracting** — where today's parcel still carries the
    number, the fact publishes as site history.
  - **It disagrees with itself constantly, and always between the narrative and
    a list.** 1269 vs 1299 Hyde Street, 1501 vs 1601 O'Farrell, 1931 vs 1933
    Sutter, 4004 vs 404 Third, 905 vs 1200 Stockton, 236 vs 228–248 Townsend,
    1321 vs 1324 Oak, Cedro Avenue vs Cedro Way, landmark 213 vs 214, 1440
    Newhall Avenue vs Street, 1751 vs 751 Carroll. Fifteen findings in this
    batch carry a `conflict` for it. **Resolve on whichever form EAS holds and
    state the other**; every one of these resolved cleanly that way.
  - **It is dense with people, and most of them are the point.** Physicians,
    attorneys, ministers, publishers, elected officials, athletes and musicians,
    with their offices, practices, churches and homes. The line this run drew,
    and the one to keep: take a residence only where the document itself puts it
    on one of its public lists — *Remaining Properties*, *Commemorative Sites*,
    or the designation recommendations — because that is the city publishing the
    association, and the person is then a documented public figure. **Leave the
    ones whose only role is victim**: 1145 Hollister Avenue (the home of the
    teenager a police officer killed in 1966), 599 Bright Street (a cross burned
    on the lawn) and 428 Sanchez Street (an apartment refused over race) are all
    on the document's own lists and all three are withheld here.
  - **Two of its addresses cannot be placed at all, for opposite reasons.** The
    whole Presidio is one assessor parcel, so the Presidio Social Club at 563
    Ruger Street and the Officers Club at 50 Moraga Avenue a mile away resolve
    to the same parcel and cannot be told apart. And EAS puts 20 Annie Street on
    the Monadnock Building's parcel while the document puts the Dawn Club in a
    basement by the Palace Hotel's service entrance across the street; nothing
    in the text decides between them.

- **Verified:** 2026-08-29 (New Deal statement: read all 244 pages — the
  Depression and First New Deal chapters, the WPA and PWA chapters with their
  thirteen project tables, the USHA public housing chapter, the WPA fine arts
  chapter and its four art tables, the Golden Gate International Exposition and
  preparations-for-war chapters, the evaluation of New Deal design, the
  registration requirements, the preservation recommendations with their
  registered and recommended lists, and the appendix, which is an agency glossary
  and holds no addresses. **138 findings, 99 published on 76 pages**, 54 of them
  created by this run, across 30 neighborhood directories with `mission` (8
  facts), `outer-richmond` (11 on 5 pages) and `tenderloin` (5) at the head.
  **4 conflicts are stated on pages and 1 construction date disagrees with the
  assessor** — Glen Park Elementary, 1935 in the document against the roll's
  1934. Two resolved findings were declined: the Sunshine School's second
  address, which is the same parcel as the first, and the firehouse contracted
  for at 52 Waller Street, which the document says was never built and which
  does not warrant a page. Thirty-seven never reached a parcel: 26 addresses EAS
  no longer holds, 5 condominiums, 3 ranges now split across parcels, 2 that EAS
  holds without a parcel, and South Airport Boulevard, which is in San Mateo
  County. Three more were rejected outright as outside the city — the Cow Palace
  in Daly City, Mills Field, and Sharp Park in Pacifica. Coverage note: this
  document is read in full and nothing in it is outstanding. Its subject overlaps
  the Modern Architecture and Landscape Design statement (issue #81) and the
  Modernistic Styles statement (issue #85), neither of which has been read.)
- **Verified:** 2026-08-29 (African American citywide statement: read all 321
  pages — the introduction and its list of the eleven designated landmarks, all
  eight historic-overview chapters from the Mexican era to the 2018 epilogue
  with their per-chapter *Remaining Properties* and *Commemorative Sites* lists,
  the evaluation guidelines, the goals and recommendations with the designation
  and plaque-candidate lists, the bibliography, and both appendices, which list
  people and organisations and hold no addresses. Two scans were run over every
  page, one for named streets and one for the ordinal-numbered streets the first
  cannot see. **248 findings, 180 published on 174 pages**, 117 of them created
  by this run, across 28 neighborhood directories with `bayview-hunters-point`
  (48 facts on 47 pages), `western-addition` (23 on 23) and `pacific-heights`
  (19 on 17) at the head. **15 conflicts are stated on pages and 1 construction
  date disagrees with the assessor** — 111 Raymond Avenue, 1926 in the document
  against the roll's 1922. Five resolved findings were declined: three withheld
  on privacy grounds (1145 Hollister Avenue, 599 Bright Street, 428 Sanchez
  Street, each naming a private individual as a victim), St. Francis Square,
  whose parcel has no row on the secured roll, and 2159 Golden Gate Avenue,
  where the page already carries the fact from the Board of Supervisors'
  landmark-initiation resolution and the renderer cannot reproduce that page.
  Sixty-four never reached a parcel: 50 addresses EAS no longer holds, 8
  condominiums, 2 in the Presidio's single parcel, 1 on a street the city no
  longer registers (Farren Street), 1 retired parcel (700 Brotherhood Way), 1
  EAS holds without a parcel, and 20 Annie Street. Coverage note: this document
  is read in full and nothing in it is outstanding. Its subject overlaps the
  LGBTQ+ statements (issues #63, #64, #65) on Tenderloin and Fillmore addresses,
  and the New Deal statement, already read, on Aquatic Park and Westside
  Courts.)

## The LGBTQ citywide statement

- Donna J. Graves and Shayne E. Watson, *Citywide Historic Context Statement for
  LGBTQ History in San Francisco*, prepared for the City and County of San
  Francisco, adopted by the Historic Preservation Commission November 18, 2015;
  final report dated March 2016 (413 pp.), source id `lgbtq-context-statement`.
  Listed on the SF Planning page as "Citywide Historic Context Statement for
  LGBTQ History in San Francisco (Adopted 2016)". **Not in the M-Files vault** —
  the project page `https://sfplanning.org/project/lgbtq-historic-context-statement`
  links three PDFs straight from S3, and the adopted one is
  `https://sfplanning.s3.amazonaws.com/default/files/Preservation/lgbt_HCS/FinalLGBTQ_HCS_March2016.pdf`.
  The other two are the October 2015 draft and a 2014 event flyer; the draft is
  the version the Glen Park statement quotes as "the 2015 Citywide Historic
  Context Statement", so a citation that names 2015 may mean either. Born
  digital (InDesign), so `pdftotext -layout` gives clean text and no OCR risk.
  **Printed page = PDF page − 4.**
- **Where the addresses are.** There is no appendix inventory. The yield comes
  from four places, and the last two are worth going to first:
  - **The narrative chapters** (pp. 1–318), which name bars, bathhouses,
    nightclubs, bookstores, clinics, churches, theatres, presses and
    organisations by street number almost continuously — the great majority of
    the harvest.
  - **The evaluation framework** (ch. 5, pp. 332–355), whose worked examples
    name about thirty buildings against a criterion each, usually with the
    sharpest one-line statement of why the building matters.
  - **The recommendations** (ch. 6, pp. 356–369), which carry three flat
    name-and-address lists: the three existing city landmarks designated for
    LGBTQ significance, about sixty properties named as potentially eligible for
    local, state or national listing, and about twenty already-designated
    landmarks whose statements of significance could be expanded. These lists
    are the closest thing the document has to an inventory and they are
    machine-readable as they stand.
  - **The AIDS epidemic tour** (pp. 363–364), twelve addresses each with a
    one-sentence statement of what happened there.
- **Cautions:**
  - **Footnote markers manufacture addresses.** The single most expensive trap
    in this document, and the reason the run scanned for it explicitly. See
    [../LESSONS.md](../LESSONS.md). The eleven
    phantoms here were 537 Fifth Street, 539 Market Street, 545 Turk Street, 908,
    909 and 911 Polk Street, 1054 Eighteenth Street, 1251 A Valencia Street, and
    91, 649 and 673 (Supreme Court and Tommy's Place references). *545 Turk
    Street, 908 Polk Street and 909 Polk Street are real, resolvable addresses on
    real streets* — nothing downstream would have caught them.
  - **The index and bibliography are pure noise.** PDF pages 380–413 produce
    entries like "371 Up Your Alley" and "293 Faery Circle" out of page-number
    lists. Stop the scan at PDF page 379.
  - **The pages are often already written.** Eighteen of 307 resolved findings
    restated a fact the page already carried, nearly all in the Castro and North
    Beach, where earlier runs on the Corbett Heights and North Beach statements
    had already landed. One of them, the Harvey Milk camera shop, would also have
    put a wrong date beside a right one: this statement dates his election to
    1978, where the page already said 1977, the year of the vote. **Run
    `check.py --overlap` before publishing.**
  - **The statement gives the Club Turkish Baths / Bulldog Baths two addresses**
    — 132 Turk Street (p. 85) and 182 Turk Street (p. 88) — and they are
    different parcels. Both pages carry the disagreement in `unknowns`.
  - **Buildings it calls not extant are numerous** and were not made into
    findings, with two exceptions: 330 Grove Street and 399 4th Street, whose
    *sites* the evaluation framework names as potentially significant for
    subsurface material. That is a claim about the parcel, not the building, and
    it is publishable where a bare "the building is gone" is not.
  - **People.** This is the one statement in the set where the privacy rule
    needs a line drawn in advance rather than applied case by case. Businesses,
    organisations, clinics, churches and venues are unproblematic. Residences
    were taken only where the occupant is a public figure in this history and the
    residence is what makes the building significant — the Lyon and Martin house
    on Duncan Street, the Duncan and Jess house on 20th Street, the Waddell house
    on Albion Street, all of which the statement itself puts forward as landmark
    candidates. **Passages naming private individuals as arrestees, defendants or
    victims were excluded at extraction**: the 1918 Baker Street scandal, the
    1895 cross-dressing arrest on McAllister Street, the 1954 Tommy's Place
    prosecutions, and the 1977 killing outside Whiz Burger at 700 South Van Ness
    Avenue. Each of those is a real address with a real story and no page here.
  - **EAS zero-pads single-digit ordinal streets** — `04TH`, `06TH`, `09TH` —
    but not double-digit ones (`10TH`, `19TH`). `resolve_eas.py` handles it; a
    hand-written query against the cache will not.

- **Verified:** 2026-08-30 (LGBTQ citywide statement: read all 413 pages — the
  introduction, all ten historical themes of chapter 2 from the 19th century to
  the AIDS epidemic, the methodology, the how-to guide, the eleven-theme
  evaluation framework and the recommendations with their three property lists
  and the AIDS tour. Two scans were run over every body page, one for named
  streets and one for the ordinal-numbered streets the first cannot see; the
  index and bibliography, PDF pages 380–413, were excluded after sampling showed
  they yield only artifacts. 710 candidate mentions, of which **eleven were
  phantoms manufactured by inline footnote markers** — the trap this document
  taught, now in AGENTS.md. **382 findings, 289 published on 280 pages**, 143 of
  them created by this run, across 27 neighborhood directories with `mission`
  (51 facts), `castro` (46), `tenderloin` (41) and `south-of-market` (28) at the
  head. Eighteen resolved findings were declined, every one of them because the
  page already carried the fact from an earlier run on a neighbouring statement —
  the discovery that produced `check.py --overlap`. Seventy-five never reached a
  parcel: 48 addresses EAS no longer holds, 18 condominiums, 7 EAS holds without
  a parcel, and 2 on streets the city does not register (Adler Place, now Jack
  Kerouac Alley, and Kezar Drive). One disagreement is stated on pages: the
  Club Turkish Baths at both 132 and 182 Turk Street. Coverage note: this
  document is read in full and nothing in it is outstanding. Its subject overlaps
  issue #64 (Sexual Identity Based Subcultures, 2004) and issue #65 (LGBTQ+
  Cultural Heritage Strategy, 2020), both untouched, and it is the document the
  already-read Glen Park statement quotes at length.)

## The Russian American citywide statement

Nina Bogdan, *Russian American Historic Context Statement*, adopted 15 October
2025, 169 pages. Source id `russian-american-context-statement`. Cite
`https://sfplanning.org/node/3132`; fetch the vault REST path in the entry
above. Printed page = PDF page − 1.

- **Shape of the yield — four seams, and the appendices carry two thirds of
  it.** The narrative (printed pp. 13–113) names about ninety addresses with a
  date attached, most densely in the Potrero Hill, interwar Fillmore and
  post-war Richmond sections. Section D (pp. 114–137) evaluates eleven named
  properties one at a time, with architects, builders, construction years and
  eligibility findings — this is the richest part per page. Two keyed appendix
  maps follow: **Appendix A**, the interwar "Russian center" in the Fillmore
  and Western Addition (131 commercial entries, 28 social/educational, 6
  religious, 6 non-Russian venues), and **Appendix B**, post-war "Little
  Russia" in the Richmond (38 commercial, 11 social/educational, 6 religious).
  Tables 1, 3, 4 and 5 in the narrative add nineteenth-century churches,
  1933–34 places of worship, newspaper offices and consular offices.
- **Check every locator against the PDF before you close the books.** Printed
  page = PDF page − 1 here, but `pdftotext` emits the running header *before*
  the body of the page it belongs to, so an index built by taking the first
  page marker at or after a line is off by one — the marker at or *before* the
  line is the right one. Forty-five of this run's 365 locators were wrong on
  that account and were corrected by re-extracting each cited page and looking
  for the finding's own quoted span. A cheap loop, and broken citations are the
  most common real defect this module produces.
- **Read the appendix key lists from `pdftotext`'s raw reading order, not
  `-layout`.** The keys are three columns of numbered entries. `-layout`
  interleaves them line by line, so a wrapped entry in column 1 runs into
  column 2's next line; the untagged raw order emits each column as one
  contiguous block and reads perfectly. The map schematics on the facing pages
  are the reverse — unreadable either way, and unnecessary, because every
  numbered pin has a key entry.
- **The appendix entries are dated by their table, not by themselves.** Sixty
  of them print a decade or a year; the rest print none, and the date for those
  is the table's own heading — Appendix A's subtitle says "1920s-1940s",
  Appendix B's says "ca 1940s-present" with a note that every unmarked entry is
  post-World War II. Sixty-nine findings in this run were first written with a
  decade nobody had stated. See [../LESSONS.md](../LESSONS.md).
- **The statement tells you, twice and in terms, which of its addresses cannot
  become pages.** "All addresses/buildings listed in the area of O'Farrell and
  Fillmore or Webster streets are no longer extant due to the extensive
  redevelopment after World War II" (p. 49), and the recommendations chapter
  repeats it. That is a resolution instruction: **137 of the 164 findings that
  never reached a parcel came back "no EAS record", almost all of them in those
  blocks.** The dangerous ones are the survivors — an address the redevelopment
  erased whose number the city later reissued on the new building. Comparing
  the assessor's year built with the latest date the statement gives caught 22
  of those; the worst was 802 McAllister Street, a 1920s jeweller resolving
  cleanly onto a 1974 superblock that carries 69 McAllister numbers on one
  parcel.
- **Proprietors are named against almost every appendix entry, and they are
  occupants.** "1. Russkaia Kniga, prop. V.P. Anitchkoff … 3. Russian Center
  Market, prop. Konstantin Liotweizen …" — a shop's proprietor is its owner and
  occupant, which the privacy limits bar, so this run recorded the business,
  the trade and the address and left every proprietor, physician, dentist and
  studio teacher out at extraction. Architects, builders, structural engineers
  and muralists are recorded: Julia Morgan (953 De Haro Street), John Wright and
  Wright & Sanders (864 Fulton Street), Henry Geilfuss (1198 Fulton Street),
  Emil A. Neumarkel (2450 Sutter Street), Joseph Esherick with Constantin
  Chekene (490 12th Avenue), Oleg Ivanitsky (6210 Geary Boulevard), Falch and
  Knoll (3365 19th Street), Victor Arnautoff, Gleb Ilyin, Feodot Zadorojny,
  Anton Refregier and Carl Huneke.
- **It disagrees with itself often enough to plan for it**, and eight of those
  disagreements are now on pages: the Westerfeld House's landmark number (#134
  in the preface, #135 in the narrative) and its National Register reference
  (89000197 against 89000179); the Old Holy Virgin Cathedral's style (German
  Renaissance in the evaluation, German Gothic in the narrative); the Kolobok
  Theatre's building (altered but extant in the text, "no longer extant" in the
  figure caption); the Russian Renaissance restaurant's address (5241 Geary
  Boulevard in the narrative and recommendations, 5421 in Appendix B); the
  Church of Christ the Savior's second address (2040 Anza Street in the
  narrative, 2050 in both appendices); the Molokan church's date (built 1929,
  founded 1930); the Russian Children's Day Home (2174 Post Street in the
  narrative, 2147 in the recommendations); and the Russian Center's completion
  year, where the statement itself names and rejects the 1907 some sources give.
- **It also flags one of its own sources as wrong**, twice worth following: the
  Moscow-affiliated church "at 163 Howard Street" is corrected in a footnote to
  1630 Howard between 12th and 13th Streets, and the correction is right.
- **Filing was a per-finding judgement, not a switch.** `--area-from-nhood` and
  the nearest-published-page rule disagreed on 66 of 198 resolutions and split
  about evenly on which was right. The nearest-page rule won wherever the site
  had settled a block (5200–5600 Geary Boulevard under `inner-richmond`, 1941
  Irving Street under `inner-sunset`, 514 Larkin Street under `nob-hill`, 3031
  Steiner Street under `pacific-heights`); the analysis neighborhood won where
  it had not (Geary Boulevard above 5700, 332 and 436 Balboa Street, 573 22nd
  Avenue, 1320 Castro Street). Twenty-one paths were set by hand and every one
  says so in its `resolution.method`.
  - **10th Avenue's Richmond half is filed under `inner-sunset` in places.**
    The site carries `inner-sunset/10th-avenue/718`, which is north of Golden
    Gate Park and cannot be the Inner Sunset; the nearest-page rule inherits
    that and sent 594 and 738 10th Avenue after it. Both were moved to
    `inner-richmond`. The same shape put 26 Balboa Street under
    `lone-mountain`.
- **The Presidio is not in EAS.** 130 Fisher Loop, the Interfaith Center where
  Victor Arnautoff's 1935 Presidio mural hangs, has no EAS record at all —
  federal land. It stays unresolved.

- **Verified:** 2026-08-30 (Russian American citywide statement: read all 169
  pages — the preface and methodology, all five historical periods of section
  C, the four property-type frameworks and eleven worked property evaluations
  of section D, the recommendations, Tables 1 and 3–5, and both keyed appendix
  lists. 338 distinct number-and-street candidates found by regex and
  reconciled against a full reading. **365 findings, 179 published on 164
  pages**, 136 of them created by this run, across 21 neighborhood directories
  with `inner-richmond` (35 facts), `pacific-heights` (32), `outer-richmond`
  (23) and `western-addition` (14) at the head. Twenty-two resolved findings
  were declined, every one because the assessor dates the building on the
  parcel decades after the latest date the statement gives — the Western
  Addition redevelopment, mostly, plus 1915/1919 Sutter Street on a 1978
  Japantown parcel and 101 Hayes Street on a 2018 one. 164 never reached a
  parcel: 137 addresses EAS no longer holds, 17 condominiums or parcels the
  roll classes as condominiums, 8 on streets EAS does not carry (South Park's
  low numbers and Fisher Loop in the Presidio), and 2 recorded ranges now split
  across parcels the record does not choose between. Eight disagreements are
  stated on pages. Coverage note: this document is read in full and nothing in
  it is outstanding. It names the Jewish historic context statement as a
  related theme and says the German American and Clubs and Social Halls
  statements are in progress — the third of those is issue #69.)

## The Early Settlement Era Styles statement

Branden Gunn and Alex Westhoff, San Francisco Planning Department, *Early
Settlement Era Styles (1848-1906) Historic Context Statement*, Context:
Architectural Methods & Styles, dated 19 March 2025, 42 pages. Source id
`early-settlement-era-styles-context-statement`. Cite the SharedLinks URL in the
entry above; fetch the REST content path. Printed page = PDF page.

- **The third of the styles series, and the first whose yield is a list rather
  than the captions.** Where the Victorian and Progressive Era statements are
  carried by their figures, this one's dense seams are two plain bulleted
  lists: **Existing City Landmarks** on pp. 16-17, which gives a landmark
  number, an address, a style and a year for thirteen properties, and
  **Religious Structures** on p. 29, which gives eight more churches with
  addresses and years. Between them they are two-thirds of the harvest. The 24
  figures add nine more. *Read the lists before the captions in a statement
  this early — the pre-1906 city has few enough survivors that the document can
  simply enumerate them.*
- **It is the most self-contradicting document in the series.** Three build
  years are given twice and differently by the statement itself: Old St.
  Patrick's Church at 1820 Eddy Street (circa 1854 in the landmark list, circa
  1852 in the Fig. 11 caption), the Nightengale House at 201 Buchanan Street
  (1882 in the list and the caption, 1878 in the Carpenter Gothic narrative) and
  the Old Mint at 88 Fifth Street (1874 in the list and the Fig. 1 caption,
  circa 1869 in the Greek Revival statement of significance). All three are
  stated on the pages' `unknowns`, unadjudicated. **The Nightengale House is
  the useful one: the roll says 1878, agreeing with the narrative against the
  landmark list** — the reverse of the Progressive Era pattern, where the
  caption was the roll leaking in. So the caption-versus-narrative split does
  *not* have a fixed direction across the series; check the roll each time
  rather than assuming which half borrowed.
- **It prints a landmark's street number transposed, and the department's own
  sibling statement has it right.** The Feusier Octagon House is **1607 Green
  Street** here and **1067 Green Street** in the Victorian Era Styles
  statement — same landmark number 36, same house. EAS has no 1607 Green, and
  1067 Green already carried the sf-planning survey record FEUSIER OCTAGON
  HOUSE/KENNY RESIDENCE from the victorian-era-styles pass. Resolved on the
  landmark number and the building name, not on the street number. *Where a
  statement's address does not exist, check the other statements in the series
  before declaring it unresolvable — the series covers the same landmarks
  repeatedly and one of them usually has the number right.*
- **Its two non-extant buildings behave differently, and only one is
  `rejected`.** 555 Harrison Street, a Gothic Revival house on Rincon Hill
  photographed circa 1865, is `unresolved`: the street is still there and the
  block face now runs 525 and 575, so a later pass could still place the parcel.
  37 Sterling, the St. John Prodromos Greek Orthodox Church, is `rejected`:
  **EAS holds no addresses on Sterling at all**, and the statement itself puts
  the site under what is now the Bryant Street onramp to the Bay Bridge. A
  street the address registry does not carry is the difference between the two.
- **Four buildings it names carry no street number** and are not findings: the
  Old Mint given only as "5th and Mission Streets" in the narrative (the
  landmark list supplies 88 Fifth Street), the Yerba Buena Island Light Station
  Keeper's Quarters of 1873, the Napier Lane cottages of circa 1875-1890, and
  the Sutro Baths.
- **People.** The landmark names are the city's own designations and were
  already on their pages. The one caption naming a person — the Rincon Hill
  house of Benjamin Horn at 555 Harrison Street — was extracted as the building
  and the style, without the name.

- **Verified:** 2026-08-31 (Early Settlement Era Styles: read all 42 pages of
  the adopted PDF — the preface and contributors, the introduction, the historic
  context from the Ohlone through the Mexican era, the Gold Rush, urban
  expansion and the Gilded Age, the Existing City Landmarks list, all three
  style themes (Greek Revival 1848-1885, Gothic Revival 1848-1906, Folk
  Victorian 1865-1906) with their narratives, evaluation criteria, eligibility
  standards, character-defining features and integrity considerations, the Early
  Vernacular section, all 24 figures and the bibliography. **32 findings from 31
  numbered-address mentions, 29 published on 28 pages**, 8 of them created by
  this run, across 13 neighborhood directories with `mission` (7 facts),
  `north-beach` (3) and `western-addition` (3) at the head. One finding was
  declined: 3281 16th Street, where the page already carried St. Matthew's
  Church as Gothic Revival, built 1907 by the German Evangelical Church, from
  the Mission Street survey. One never reached a parcel — 555 Harrison Street,
  non-extant at a number EAS no longer holds — and one was rejected, 37
  Sterling, on a street EAS does not carry. Sixteen conflicts are stated on
  pages: three of the statement's disagreements with itself, one address
  disagreement with the Victorian Era Styles statement, one with the Duboce
  Triangle statement over St. Francis Lutheran Church (1900 against 1905), and
  eleven dating disagreements with the assessor's roll. Coverage note: this
  document is read in full and nothing in it is outstanding. It names Early
  Residential Development (1848-1899) and Developer Tracts (1880-1989) as in
  progress and the Architecture, Planning, & Preservation Professionals
  biographies as adopted — issues #79 and #86 respectively — plus Downtown Core,
  Religious & Spiritual Institutions and Cultural Institutions as planned or in
  progress and not yet issues.)

## The Modern & Postmodern Architectural Styles statement

Hannah Lise Simonson, Page & Turnbull, for the San Francisco Planning
Department, *San Francisco Modern & Postmodern Architectural Styles (1960-2000)
Historic Context Statement*, adopted 21 August 2024, 189 pages. Source id
`modern-postmodern-styles-context-statement`. Cite the SharedLinks URL in the
entry above; fetch the REST content path. Printed page = PDF page.

- **The largest and densest of the styles series, and the reason is that it has
  no inventory.** 189 pages, no appendix table, no APN anywhere, and 224
  numbered-address mentions — more than the four earlier styles statements put
  together. Its subject is the late twentieth century, so nearly every address
  it prints carries an architect, a firm or a year, and the narrative names
  buildings continuously rather than saving them for a table.
- **Appendix B is the single densest page, and it contradicts the body.**
  "Shortlist of Representative Sites (1970-2000)" is 65 entries, nearly all with
  an address, a year and an architect — read it before deciding a themed
  statement is thin. It disagrees with the body on five: 162 versus 124 24th
  Avenue, 457 Fulton Street 1991-2 versus 443 Fulton Street 1982, the Hermitage
  1980-2 by Joseph Esherick versus 1982 by George Homsey, the Gleeson residence
  1988 versus 1991, and a Francisco Street house 1985 versus 1982. *Neither half
  of a document like this outranks the other; state the disagreement and, where
  it is the street number itself that differs, leave the finding unresolved.*
- **Three of its streets are not streets in the city's address register**, and
  they cost the batch its three most famous buildings: Embarcadero Center, One
  Maritime Plaza (the Alcoa Building) and 24 Willie Mays Plaza (the Giants
  ballpark) have no EAS record under those names. Nothing in the resolver can
  reach them; they are `unresolved`, and a person who knows the corresponding
  street address is what would move them.
- **Condominium conversion takes 18 of its 35 losses** — Ghirardelli Square,
  Fontana Towers, Levi's Plaza's second address, the Oriental Warehouse Lofts,
  the Natoma Street lofts, Castro Commons, the Haight Street Lofts and the
  Hermitage among them. A statement about late twentieth century housing loses
  its best housing to the condominium map; expect it.
- **Its dates disagree with the assessor constantly, and mostly for a reason.**
  See the trap above: 74 disagreements, of which only 34 were written to pages
  as `completed_conflict` because the rest are the statement dating an addition
  or a conversion rather than the parcel.
- **People.** The document names architects, engineers, landscape architects,
  graphic designers, critics and firms throughout, and those are all nameable.
  It also uses client surnames as building names — the Koret, Gleeson, Brown,
  Barnes, Glickman, Willenborg and Corson-Heinser residences and the
  Iann/Stolz house among them. **Those are owners, not practitioners**, and the
  names were dropped at extraction: the pages carry "a residence by Frank
  Israel", not the family's name. Architects' own houses are the exception that
  needs no exception — the R. Mittelstadt Duplex is named for the man who
  designed it. Two addresses were seen and not recorded at all, because the only
  fact attached to each is who lived there: 1218 Montgomery Street and 500 Capp
  Street.
- **It states a great many eligibility findings in prose rather than in codes**
  — "appears eligible under California Register Criterion 3", "does not appear
  to be individually eligible" — and those judgements are the point of a context
  statement. They go in the panel's note, not in a status-code row, because the
  document assigns no status codes at all.

- **Verified:** 2026-08-31 (Modern & Postmodern Architectural Styles: read all
  189 pages of the adopted PDF — the preface, contributors and introduction; the
  historic context chapters on Late, Post & New Modernism, professional practice
  and education, criticism and exhibitions, San Francisco in the late twentieth
  century, redevelopment and anti-Manhattanization, the public realm and POPOS,
  historic preservation and adaptive reuse, the environmental movement, the
  live/work ordinance and late twentieth century landscape architecture; the
  three themes and four sub-themes with their evaluation criteria, eligibility
  standards, character-defining features and integrity considerations; all 190
  figures; the bibliography; and Appendices A, B and C. **224 findings, 182
  published on 177 pages**, 108 of them created by this run, across 31
  neighborhood directories with `financial-district` (29 facts),
  `south-of-market` (16), `east-cut` (14) and `chinatown` (11) at the head.
  Seven were declined: two duplicates of facts the pages already carried from
  other surveys, two parcels with no row on the 2025 secured roll so no page
  could be seeded, one same-parcel duplicate at 700 Market Street, one
  contradictory second address for Fulton Mews, and 1111 8th Street's 1951
  garage, already documented. 35 never reached a parcel: 18 condominiums, 13
  with no EAS record, 3 on streets EAS does not hold, and 1 range now split
  across parcels. 25 disagreements the statement has with itself are stated on
  pages, and 34 date disagreements with the assessor. Coverage note: this
  document is read in full and nothing in it is outstanding. It names the
  *Modern Architecture and Landscape Design, 1935-1970* statement as the
  document it extends — issue #81 — and the *Architecture, Planning & Preservation
  Professionals* biographies as its companion for architects of merit, issue #86,
  whose Appendix A lists 40 more practitioners for that collection.)

## The Modernistic Styles statement

Elena Moore, San Francisco Planning Department, *Modernistic Styles (1925-1965)
Historic Context Statement*, Context: Architectural Styles, adopted 15 February
2023, 36 pages. Source id `modernistic-styles-context-statement`. Cite the
SharedLinks URL in the entry above; fetch the REST content path. Printed page =
PDF page.

- **It is an addendum, and the addendum shape decides where the addresses
  are.** The document says outright that it exists to give Art Deco a narrative
  and an evaluative framework and to add what has been learned about Streamline
  Moderne since; the International Style keeps its framework in the *Modern
  Architecture and Landscape Design, 1935-1970* statement. So International
  Style gets two pages against nine each for the other two — and still yields
  four addresses, every one of them a figure caption. *A sub-theme a statement
  has deferred elsewhere is still worth reading closely: it has no framework
  text to dilute it, so what is left is almost entirely examples.*
- **Nearly every address carries an architect or a builder**, which is what
  makes 36 pages worth 25 addresses: Timothy Pflueger, Andrew H. Knoll, Harold
  Stoner, John Elkin Dinwiddie, Conrad Kett, G. Albert Lansburgh, Irvine
  Goldstine, H.C. Baumann, Richard Neutra, Henry Howard and Mario Ciampi, plus
  the tract builders F. & T. Rossich, L.L. & M.L. Wold, the Golden Gate
  Investment Company and Claude T. Lindsay. The Sunset tract builders are the
  reason the neighborhood tops the table.
- **Two of its addresses are remodels, not buildings**, and the date to record
  is the remodel's: 200-16 Powell Street, refaced in Art Deco in 1934, and 2205
  Mission Street, remade in the Streamline Moderne over 1937-38. The roll gives
  2205 Mission as 1919, which is the building and not the fact.
- **Its condominium losses are the two it can least afford.** The Malloch
  Building at 1360 Montgomery Street — the statement's headline example of the
  rare architect-designed Streamline Moderne residence — is thirteen unit
  parcels in EAS, and 2944 Jackson Street is two. Both `unresolved`. *A
  statement whose subject is distinguished apartment buildings will lose its
  best examples to condominium conversion; expect it and do not read the loss
  as a resolution failure.*
- **Four of its mentions were already fully on their pages** and were declined:
  Marina Middle School, Francis Scott Key Elementary and 999 Van Ness (the
  Ernest Ingold showroom) from the New Deal, PPIE/Marina and Van Ness auto row
  passes, and 200-16 Powell from the New Deal statement, which had already
  recorded the Federal Housing Administration facade programme behind the 1934
  remodel. **This statement overlaps the New Deal statement hard** — both cover
  the same PWA schools and the same FHA storefront modernisation — so run
  `check.py --overlap` before writing anything from it.
- **People.** The document names architects, builders and firms throughout and
  no residents; the Art Deco and Streamline Moderne narratives are about the
  practitioners, so the whole harvest is nameable under the privacy limits.

- **Verified:** 2026-08-31 (Modernistic Styles: read all 36 pages of the adopted
  PDF — the preface and contributors, the theme introduction, the historic
  context (the Roaring Twenties, the Great Depression, the Modernistic era in
  San Francisco and its architecture), all three sub-themes with their
  narratives, evaluation criteria, eligibility standards, character-defining
  features and integrity considerations, all 31 figures and the bibliography.
  **25 findings, 20 published on 20 pages**, 11 of them created by this run,
  across 10 neighborhood directories with `sunset-parkside` (7 facts) and
  `mission` (5) at the head. Three findings were declined as facts the pages
  already carried in full: 3500 Fillmore Street (Marina Middle School), 999 Van
  Ness Avenue (the Ernest Ingold showroom) and 200-16 Powell Street (the Omar
  Khayyam's remodel). 1530 43rd Avenue and 55 Schwerin Street overlapped too but
  were kept, because the Art Deco attribution is this statement's own and the
  New Deal statement calls both schools PWA Moderne. Two never reached a parcel, both condominium unit
  stacks: 1360 Montgomery Street (13 unit parcels) and 2944 Jackson Street (2).
  One conflict is stated on a page, where this statement dates Francis Scott Key
  Elementary to 1938 against the New Deal statement's 1936/1939/1940 sequence
  and the roll's 1935. Coverage note: this document is read in full and nothing
  in it is outstanding. It is an addendum to the *Modern Architecture and
  Landscape Design, 1935-1970* statement, which is issue #81, and names the
  Sunset District Residential Builders and Auto Suburbanization statements as
  related.)

## The Victorian Era Styles statement

Anne Greening and Elena Moore, *Victorian Era Styles (1870-1910) Historic
Context Statement*, adopted 2022, 45 pages. Source id
`victorian-era-styles-context-statement`. Cite the SharedLinks URL in the entry
above; fetch the REST content path. Printed page = PDF page.

- **Shape of the yield — it is the figure captions, and nothing else.** No
  appendix, no inventory table, no APN, no survey results anywhere in the
  document. The five style themes (Italianate/Flat-Front Italianate,
  Stick/Eastlake, Queen Anne, Second Empire, Richardsonian Romanesque) each run
  narrative → evaluative framework → eligibility standards → character-defining
  features → integrity considerations → figures, and every one of the 43
  figures with an address gives style, address, year and usually a landmark
  number. The narrative adds a handful more, always the same buildings the
  figures illustrate, plus the "Geographic Boundaries" and "Property Type
  Description" rows of the framework tables, which name the known example of a
  style for a property type. **45 mentions in 45 pages**, which is the densest
  per-page rate this source has produced.
- **The caption years for the undesignated examples are the assessor's.** Nine
  of the eleven non-landmark examples are dated exactly 1900 — including a row
  of flat-front Italianate dwellings, in a document whose own period of
  significance for that style ends in 1885. 725 Castro Street's roll
  `year_built` is 1900, which settles it. The landmarks' years are researched
  and are evidence. This run published the style attributions and dropped the
  1900s; the general lesson is in [../LESSONS.md](../LESSONS.md).
- **Four of its printed ranges are rows of separate houses**, not one
  building's two-number address: 1104-1118 Tennessee, 725-733 Castro, 905-911
  Minnesota and 710-718 Steiner (the Painted Ladies, six houses). Only the two
  numbers the document prints were recorded, one finding each. Three others —
  200-202 Fair Oaks, 351-353 Divisadero, 500-502 Divisadero, 289-93 Divisadero,
  1-21 Mission — are single buildings and resolve as ranges.
- **The one building it names with no number** is the east side of Harrison
  Street between 21st and 22nd, "Olsen's Queen Anne Cottages", an eligible
  district. Unresolved, and it cannot become anything else.
- **Three of the 45 mentions are inside citations to other documents** — a
  footnote naming the ordinance that designated 22 Beaver Street, a figure
  source credit for the 90-92 Second Street designation report, and a
  bibliography entry for the National Register nomination of the house at 584
  Page Street. They were recorded at low confidence and all three declined: the
  pages already carried what they assert. *Extracting them anyway was still
  right — the decline is a record that they were looked at.*
- **It contradicts itself once,** about the Feusier Octagon House at 1067 Green
  Street: the narrative says 1856, the caption to Fig. 35 says 1858. Stated on
  the page's `unknowns`, unadjudicated.
- **The Bayview Opera House is here under its old address.** The statement
  gives 1601 Newcomb Avenue, which EAS no longer holds; the city addresses the
  building 4701-4705 Third Street, and this repo's page already carried 1601
  Newcomb as an alias from the `bvhp-area-b-context-statement` pass, with the
  same landmark number. That made it an identification rather than an
  inference. *Where a statement gives an address EAS has retired, check the
  repo's own aliases before declaring it unresolvable.*
- **Two of its buildings are not on buildable parcels.** St. Charles School at
  3250 18th Street sits on parcel 3574127, which has no row on the 2025 secured
  roll, so `seed_pages.py` skips it — resolved with nowhere to publish. The
  Sharon Building at 300 Bowling Green Drive resolves to parcel 1700001, all
  4.2 million square feet of Golden Gate Park; its fact went on the park's own
  page as a timeline entry, following the `new-deal-context-statement` pass,
  which already put Kezar Pavilion and the Beach Chalet there.
- **People.** The landmark names are the city's own designations — Haas-
  Lilienthal House, Westerfeld House, Whittier Mansion — and every one of them
  is already on its page through `historic_status.survey_name`, so this run
  wrote no names at all. The document names no residents.

- **Verified:** 2026-08-30 (Victorian Era Styles: read all 45 pages of the
  adopted PDF — the preface, the Gilded Age historic context, all five style
  themes with their narratives, evaluative frameworks, eligibility standards,
  character-defining features, integrity considerations and 43 figures, and the
  bibliography. **45 findings, 37 published on 37 pages**, 20 of them created
  by this run, across 14 neighborhood directories with `pacific-heights` (7
  facts), `haight-ashbury` (6) and `hayes-valley` (6) at the head. Six resolved
  findings were declined: three were citation-only mentions the pages already
  answered, two were 725 and 733 Castro Street where the Eureka Valley
  statement's panel already gives the style, and one — 3250 18th Street — is on
  a parcel that has no roll row and so cannot have a page. Two never reached a
  parcel: 200-202 Fair Oaks, a condominium, and the Harrison Street block face
  with no street number. Four dating disagreements with the assessor are stated
  on pages and one internal contradiction on `unknowns`. Coverage note: this
  document is read in full and nothing in it is outstanding. It names four
  sibling documents as related SF Survey themes — The 1906 Earthquake &
  Reconstruction, Early Residential Development (1848-1880), Streetcar
  Suburbanization (1880-1920) and the Architects', Builders', Developers' &
  Landscape Architects' Biographies — of which the last is issue #86 and the
  second is close to issue #79.)

## The Progressive Era & Early Revival Styles statement

Elena Moore, *Progressive Era & Early Revival Styles (1890-1930) Historic
Context Statement*, adopted 18 January 2023, 82 pages. Source id
`progressive-era-styles-context-statement`. Cite the SharedLinks URL in the
entry above; fetch the REST content path. Printed page = PDF page.

- **The sibling of the Victorian Era Styles statement, and the same shape.** No
  inventory table, no APN, no survey results; ten style themes — Beaux Arts
  Classicism, Chicago School, Mission Revival, Early 20th Century American
  Commercial, Classical Revival, Tudor Revival, Colonial Revival, Dutch Colonial
  Revival, Georgian Revival, Craftsman — each running narrative → evaluation
  criteria → eligibility standards → character-defining features → integrity
  considerations → figures. **69 findings from 82 pages**, and denser per finding
  than the Victorian one because it names an architect, builder or contractor
  for most of what it illustrates: Maybeck, Pissis, Bliss & Faville, Burnham &
  Root, Bakewell & Brown, Willis Polk, Arthur Brown Jr., G. Albert Lansburgh,
  Newton J. Tharp, John Reid Jr., Henry Doelger, Lincoln U. Grant, Alphonso
  Harrington and a dozen more.
- **The bare year 1900 is the assessor's here too, and it turns up inside the
  document's self-contradictions.** Two findings carry 1900 and the roll gives
  the parcel 1900 in both cases (2731-2735 Folsom, 2843 Fillmore) — published
  as styles with the year explicitly disclaimed. More usefully, the Brandenstein
  House is dated **1904** in the narrative and in Fig. 61 but **1900** in Fig.
  63, and 1900 is what the roll says: *the caption-versus-narrative year splits
  in these statements are the roll leaking into the captions,* which is what
  decides which of the two dates is evidence.
- **It prints two street numbers for the same building three times, and the roll
  is the tiebreaker.** The Palace of Fine Arts is 3301 Lyon in the narrative and
  3601 Lyon in Fig. 5 — and that one is not an error at all, because EAS carries
  both numbers on the one parcel. The Roos House is 3500 Jackson in the
  narrative and 2500 Jackson in Fig. 36, and both exist in EAS; parcel 0586002B
  at 2500 Jackson is on the roll as built **1937**, decades after the 1909
  building described, while 0970002 at 3500 Jackson is on the roll as 1906. The
  resolver had taken the caption's number, which would have put a Maybeck
  attribution on a 1937 building. *Where a statement prints two numbers, check
  both against EAS first — if the city holds both on one parcel there is no
  contradiction — and only then use the roll year to choose.*
- **Its corner buildings come with both addresses in one caption.** The
  Ellinwood Residence is "2799 Pacific Avenue and 2498 Divisadero Street" and
  the Doolan/Larson Residence and Storefronts is "557 Ashbury Street and
  1500-1512 Haight Street". Each is one parcel and one page; the Divisadero
  number is not one EAS holds at all.
- **One parcel holds two of its named buildings.** 215 Market Street and 245
  Market Street — the Matson Building and the PG&E General Office Building — are
  one assessor parcel and one page. Two findings, one panel naming both; a
  second panel from the same survey would misattribute.
- **Its downtown addresses are condominiums more often than not.** Three of the
  four unresolved findings are condominium parcels (801 Market, 690 Market,
  218-220 Cole), which is what a citywide commercial theme costs.
- **People.** Two figure captions name a past resident of the building they
  illustrate — Alta Cottage at 1138 Filbert Street is the clear one. Neither was
  extracted; the building name went on the page and the resident did not.

- **Verified:** 2026-08-30 (Progressive Era & Early Revival Styles: read all 82
  pages of the adopted PDF — the preface, the national and San Francisco
  Progressive movement, the Progressive Era architecture introduction, all ten
  style themes with their narratives, evaluation criteria, eligibility
  standards, character-defining features, integrity considerations and 71
  figures, and the bibliography. **69 findings, 63 published on 62 pages**, 37
  of them created by this run, across 22 neighborhood directories with
  `sunset-parkside` (8 facts), `pacific-heights` (7), `marina` (5) and `mission`
  (5) at the head. One finding was declined as a duplicate — the Doolan/Larson
  building's second street address. Four never reached a parcel: three
  condominiums and the United States Post Office and Courthouse, located only as
  "7th and Mission Streets"; one was rejected, the Ellinwood Residence's
  Divisadero number, which EAS does not hold. Eight disagreements are stated on
  pages, including one where the city contradicts itself outright: this
  statement dates Our Lady of Guadalupe at 906 Broadway to 1907 and calls it
  Landmark No. 244, while the landmark listing on the page gives 1912 and No.
  204. Coverage note: this document is read in full and nothing in it is
  outstanding. It names the Architecture, Planning, & Preservation Professionals
  biographies collection as its companion for architects of merit — issue #86 —
  and the residence-park and streetcar-suburbanization themes as related.)

## The Architecture, Planning & Preservation Professionals biographies

Source id on pages: `architecture-preservation-professionals-biographies`.
Issue [#86](https://github.com/nolastan/know-this-place/issues/86).

**This is not one document — it is eight.** The landing page,
<https://sfplanning.org/project/architecture-planning-and-preservation-professionals-collection-biographies>,
serves eight separate PDFs from the M-Files vault — A–C, D–F, G–I, J–L, M–O,
P–R, S–U, V–Z — plus a Case Report and an Evaluation Framework. Each has its own
`accesskey`, and the REST content path is built the usual way. Volume A–C is
`903cd18110a5ccc974eb3e5632a9acd8f2525118c61c3ce50c3ffc7374e0bfa3` and D–F is
`5e61d57895f7a63a45f9a33bd3ee216f5a86bb2a19ca6b0ce2cc9f62584760da`. The rest are
in the landing page's own markup, one `<a>` per letter range, and this extracts
all nine with their labels:

```bash
curl -sL "https://sfplanning.org/project/architecture-planning-and-preservation-professionals-collection-biographies" \
  | python3 -c 'import sys,re,html; [print(m.group(1), "|", html.unescape(re.sub(r"<[^>]+>","",m.group(2))).strip()) for m in re.finditer(r"<a\b[^>]*accesskey=([a-f0-9]{64})[^>]*>(.*?)</a>", sys.stdin.read(), re.S|re.I)]'
```

G–I is `b4fed2f0ee80387415081f76f9f657d25c12a1398210899a92a9222f03506e7a`, J–L
`804fff9eac94b0734e9f266d1cb0f0a250f209d0b21e9fd8088d42d0fe938ee1`, M–O
`819c20a033e71980c63a96c7fcf1503b3292220b4408abf97897f8fc58c05144`, P–R
`37da3dd1abd97d61cd23d20a163f6d99f76a7aaf67f04eddf11f919d978aa651`, S–U
`6aa134fedbfb505f9869a41577817ec47d73aaaa886903d8430aea3b05cef0cc`, V–Z
`2c8863b8cbd143e02858494de6865a67321b2a33effe8b9c9dac8ccf3193d4a3` and the Case
Report `8f19a0e6e2d7843953b1632520d75ad0034502212e430c549cce9e387bc2cc5f`. **One volume is one batch is one run.** Batch ids: `biographies-a-c`,
`biographies-d-f`, and so on. **All eight volumes are read: A–C, D–F, G–I, J–L, M–O, P–R, S–U and V–Z.** The collection is finished; nothing in it remains to mine.

**The densest document this source has produced, per page.** 505 numbered-address
mentions in 118 pages — roughly one every four lines — against 224 in the
189-page Modern & Postmodern statement. It has no inventory table and no APN
anywhere; the density is in the **"Projects in San Francisco" lists**, which 66
of the volume's 73 biographies carry. Each line is `[building name, ]<address>,
<year>[, remark]`, and the practitioner is the heading above it, so every line
arrives already carrying a credit and a date. Read the lists first; the narrative
and the figure captions add perhaps a tenth as much.

### What this volume taught

- **The addresses are today's addresses, and that is checkable.** These are
  modern research documents identifying buildings that still stand, so the 1909
  renumbering does **not** apply the way it does to a period source — but don't
  take that on faith, measure it. Of 89 published pre-1910 findings with an
  assessor roll year, 30 match the source's year exactly, 53 fall within three
  years and 78 within ten. That distribution is the proof; a renumbered corpus
  would scatter. The volume also flags its own exceptions rather than hiding
  them: "8 Sea Cliff Avenue, 1914 (formally 2 Sea Cliff Avenue)" and "3054-3056
  Market Street (originally 48-50 Merritt Street)".
- **Run the same check in reverse and it finds the real error.** Sixteen
  published findings have a roll year *more than fifteen years after* the
  source's date — the fact is about a building that no longer stands on the
  parcel. Three the volume already calls demolished. The other thirteen were
  published with the disagreement stated in `unknowns`, never adjudicated,
  because "Designed by X" on a page whose building went up forty years later is
  a claim the source does not make. **This check is cheap and it is the one that
  catches a wrong page.**
- **Every project list is printed two or three times.** Once under each partner
  and once under the firm; sometimes with different dates and street types for
  the same building ("2 Clarendon Road" in two biographies, "2 Clarendon Avenue"
  in a third; the Geary Theatre 1908 in the list and 1910 in the narrative;
  401 Van Ness as the American Legion War Memorial Building, 1931, and as the
  Veteran's Building, 1932). Record each project **once**, credited to the firm
  where the volume has a firm entry, and keep the variant in `extra` — 505
  mentions collapse to 412 findings that way.
- **The people rule bites hard here and it bites at extraction.** A project list
  names private houses by their clients: the Duncan, Walberg, Fatjo, Doyle,
  Olander, Queen, Murdock, Gillespie, Osborn, Ferguson, Sonntag, Spooner, Porter
  and Waybur houses, the Payne and Meigs and Petri residences. The address, the
  architect and the year are the fact; the surname is not. Three names got past
  extraction and were caught at publication — the Charles Crocker house, the
  Clunie House, the Clunie Estate — so check the building names again before you
  write them to a page. Biographies also give home addresses in passing ("his
  home at 855 Chestnut Street", "he worked from his home at 1422 27th Avenue"):
  those are residences and never findings, though the same address may be a
  perfectly good *design* finding from another entry.
- **Office addresses are fair game and mostly unusable.** A named firm at a
  numbered address is a permitted fact, but the volume almost never dates them
  ("Bugbee held offices at 26 Montgomery Street and at 5 Third Street"). An
  undated occupancy has no component on a page to sit in; six were declined for
  exactly that. Only take them where the narrative gives a year.
- **Ranges: put the range in `extra.address_range_as_recorded`, not in
  `street_number`.** The resolver reads the range from that field and looks
  `street_number` up literally. A hyphenated `street_number` cost this run 40
  resolutions on the first pass — 809-811 Pierce Street came back "EAS has no
  address near it" while EAS holds both numbers on one parcel. Fixing the field
  took resolution from 313 to 353.
- **The volume is Department staff work, with no named consultant** — unlike
  most statements in this source, there is no Page & Turnbull or Kelley &
  VerPlanck to credit. Cite the Planning Department. The A–C cover says "Adopted
  November 17, 2021, Updated December 30, 2025", while the case report's hearing
  date is October 18, 2023; the cover is what a reader sees, so cite the cover
  and mention the update.

- **Verified:** 2026-08-31 (Architecture, Planning & Preservation Professionals,
  volume A–C: read all 118 pages of the vault PDF — the letter indexes and all
  73 biographies, each with its education, firms, cultural identification,
  narrative, footnotes, "Projects in San Francisco" and "Other notable projects"
  lists, and every figure caption. **505 numbered-address mentions → 412
  findings → 353 resolved → 317 published on 312 pages**, 201 of them created by
  this run, across 38 neighborhood directories with `pacific-heights` at the head.
  59 never reached a parcel: 25 numbers the city no longer has, 18 recorded
  ranges now split across parcels, 14 condominiums, 1 street EAS does not hold
  and 1 given only as One Maritime Plaza. 36 resolved findings were declined: 23
  already carried by a neighbouring survey, 7 on parcels with no 2025
  secured-roll row, 6 undated credits with nothing to carry them. 56 pages state
  a construction-date disagreement with the assessor and 13 state, unadjudicated,
  that the building described may not be the one standing.)

- **Verified:** 2026-08-31 (volume D–F: read all 56 pages of the vault PDF — the
  three letter indexes and all 35 biographies, each with its education, firms,
  cultural identification, narrative, footnotes, "Projects in San Francisco" and
  "Other notable projects" lists, and every figure caption. **260 numbered-address
  mentions → 208 findings → 191 resolved → 138 published on 138 pages**, 104 of
  them created by this run, across 25 neighborhood directories with
  `pacific-heights` at the head again. 17 never reached a parcel: 9 recorded
  ranges now split across parcels, 7 numbers the city no longer has, and 1
  Maritime Plaza. 53 resolved findings were declined: 50 already carried at the
  same date by a neighbourhood survey that documented the building first, 2 on
  parcels with no 2025 secured-roll row, 1 undated landscaping credit with
  nothing to carry it. 35 pages state a disagreement with the assessor — 27 on
  the construction date, 8 saying the building described may not be the one
  standing. Coverage note: volumes A–C and D–F are read in full; volumes G–I,
  J–L, M–O, P–R, S–U and V–Z are outstanding, one issue and one run each.)

- **Verified:** 2026-09-01 (volume G–I: read all 57 pages of the vault PDF — the
  three letter indexes and all 39 entries, each with its education, firms,
  cultural identification, narrative, footnotes, "Works in San Francisco" /
  "Projects in San Francisco" and "Other notable projects" lists, and every
  figure caption. **198 numbered-address mentions → 176 findings → 145 resolved
  → 115 published on 115 pages**, 63 of them created by this run, across 25
  neighborhood directories, `sunset-parkside` and `pacific-heights` at the head.
  31 never reached a parcel: 13 recorded ranges now split across parcels, 8
  numbers the city no longer has, 6 condominiums, 2 ranges printed in a form
  with no readable pair of numbers, 1 street the register does not hold, and
  1 Letterman Drive, whose parcel is the whole Presidio reservation. 30 resolved
  findings were declined: 27 already carried by a survey or statement that
  documented the building first, 2 on parcels with no 2025 secured-roll row, 1 a
  second street number on a page already carrying the fact. 64 pages state a
  construction-date disagreement with the assessor, 9 state an inconsistency in
  the record itself, and 3 state that the building described is not the one
  standing. Coverage note: volumes A–C, D–F and G–I are read in full; volumes
  J–L, M–O, P–R, S–U and V–Z are outstanding, one run each.)

- **Verified:** 2026-09-01 (volume J–L: read all 52 pages of the vault PDF — the
  three letter indexes and all 40 entries, each with its education, firms,
  cultural identification, narrative, footnotes, "Projects in San Francisco" /
  "Works in San Francisco" / "Projects Overseen in San Francisco" and "Other
  notable projects" lists, and every figure caption. **148 numbered-address
  mentions → 125 findings → 105 resolved → 91 published on 90 pages**, 55 of
  them created by this run, across 22 neighborhood directories with
  `pacific-heights` at the head for the third volume running. 20 never reached a
  parcel: 11 recorded ranges now split across parcels, 5 numbers the city no
  longer has and 4 condominiums. 14 resolved findings were declined: 12 already
  carried by a survey or statement that documented the building first, 2 second
  street numbers on parcels already carrying the fact. 35 pages state a
  construction-date disagreement with the assessor, 4 state an inconsistency in
  the record itself and 2 state, unadjudicated, that the building described may
  not be the one standing. Coverage note: volumes A–C, D–F, G–I and J–L are read
  in full; volumes M–O, P–R, S–U and V–Z are outstanding, one run each.)

- **Verified:** 2026-09-02 (volume M–O: read all 79 pages of the vault PDF — the
  three letter indexes and all 56 entries, each with its education, firms,
  cultural identification, narrative, footnotes, "Projects in San Francisco" and
  "Other notable projects" lists, and every figure caption. **417
  numbered-address mentions → 247 findings → 212 resolved → 158 published on 157
  pages**, 83 of them created by this run, across 21 neighborhood directories
  with `pacific-heights` at the head for the fourth volume running. 35 never
  reached a parcel: 15 numbers the city no longer has, 12 recorded ranges now
  split across parcels, 6 condominiums, 1 address EAS holds that no active
  parcel does, and 1 given only as One Bush Plaza. 54 resolved findings were
  declined: 42 already carried by a survey or statement that documented the
  building first, 7 on parcels with no 2025 secured-roll row, 3 undated pieces
  of work with nothing to carry them, 1 on a parcel a sibling record already
  documents, and 1 on the parcel that stands for the whole of Golden Gate Park.
  71 pages state a construction-date disagreement with the assessor and 16
  state, unadjudicated, a disagreement in the record itself or that the building
  described may not be the one standing. Coverage note: volumes A–C through M–O
  are read in full; volumes P–R, S–U and V–Z were outstanding at the start of
  this run.)

- **Verified:** 2026-09-02 (volume P–R: read all 60 pages of the vault PDF — the
  two letter indexes and all 42 entries, each with its education, firms,
  cultural identification, narrative, footnotes, "Projects in San Francisco" and
  "Other notable projects" lists, and every figure caption. **358
  numbered-address mentions → 223 findings → 187 resolved → 126 published on 125
  pages**, 49 of them created by this run, across 24 neighborhood directories
  with `pacific-heights` at the head again. 36 never reached a parcel: 16
  numbers the city no longer has, 11 recorded ranges now split across parcels, 6
  condominiums, 1 street the register does not hold, 1 range printed in a form
  with no readable pair of numbers, and 1 on Montgomery Avenue, which became
  Columbus Avenue in 1909. 61 resolved findings were declined: 56 already
  carried by a survey or statement that documented the building first, 4 undated
  pieces of work with nothing to carry them, and 1 whose recorded number is not
  a readable pair and whose parcel already credits another architect. 54 pages
  state a construction-date disagreement with the assessor and 11 state,
  unadjudicated, a disagreement in the record itself or that the building
  described may not be the one standing. Coverage note: volumes A–C, D–F, G–I,
  J–L, M–O and P–R are read in full; volumes S–U and V–Z are outstanding, one
  run each.)

- **Verified:** 2026-09-02 (volume S–U: read all 69 pages of the vault PDF — the three
  letter indexes and all 51 entries, each with its education, firms, cultural
  identification, narrative, footnotes, "Projects in San Francisco" /
  "Renovation Projects in San Francisco" and "Other notable projects" lists, and
  every figure caption. **241 numbered-address mentions → 152 findings → 110
  resolved → 75 published on 74 pages**, 52 of them created by this run, across
  27 neighborhood directories with `sunset-parkside` at the head — the first
  volume in the collection `pacific-heights` has not led. 39 never reached a
  parcel: 13 recorded ranges now split across parcels, 12 condominiums, 9
  numbers the city no longer has, 4 given only as One Maritime Plaza, One Bush
  Plaza or 1 Ferry Building, and 1 address EAS holds that no active parcel does.
  3 were rejected as buildings the volume itself marks destroyed. 35 resolved
  findings were declined: 22 already carried by a survey or statement that
  documented the building first, 9 undated rehabilitations and offices with
  nothing to carry them, 2 second street numbers on a parcel already carrying
  the fact, 1 undated credit the page already made, and 1 attached to the wrong
  building by the volume's own address.)

- **Verified:** 2026-09-02 (volume V–Z: read all 50 pages of the vault PDF — the
  four letter indexes and all 40 entries, each with its education, firms,
  cultural identification, narrative, footnotes, "Projects in San Francisco" and
  "Other notable projects" lists, and every figure caption. **132
  numbered-address mentions → 96 findings → 82 resolved → 43 published on 43
  pages**, 26 of them created by this run, across 20 neighborhood directories.
  13 never reached a parcel: 4 numbers the city no longer has, 3 recorded ranges
  now split across parcels, 2 condominiums, 2 located only as 1 Maritime Plaza
  or a pair of cross streets, 1 street the register does not hold, and 1 address
  EAS holds that no active parcel does. 1 was rejected as a building the volume
  marks destroyed. 39 resolved findings were declined — the highest share of any
  volume, 37 of them already carried by a statement that documented the building
  first. 9 pages state, unadjudicated, that the building described may not be
  the one standing or that two sources disagree. Coverage note: **all eight
  volumes are read in full and the collection is closed.**)

### What volumes S–U and V–Z added

- **A volume can misfile a building under an address that belongs to a different
  building of the same name, and the address resolves cleanly.** Gilbert Stanley
  Underwood's entry gives "US Mint, 88 5th Street, 1935-1937". 88 Fifth Street is
  the **Old Mint of 1874**, by Alfred B. Mullet — extant, landmarked, and already
  a page here; the Mint Underwood supervised in 1935–1937 is a different building
  elsewhere in the city. EAS matched, the parcel was live, and nothing downstream
  objected. *When an entry names a well-known institution, check that the address
  is the institution's address for that date — a building that moved takes its
  name with it, and the resolver only knows the number exists.*
- **A moved building's fact belongs where the building is.** The Englander House
  was built at 807 Franklin Street in 1880 and rolled to 635 Fulton Street on a
  hydraulic dolly in February 2021; the volume prints both. The construction
  credit was published at 635 Fulton, with the original address stated in the
  description, because that is the parcel the building stands on. This is the
  Russian Hill "site of today's #N" rule running the other way: *place on the
  parcel that carries the building, not the one that carries the old number.*
- **The declines are now the volume's main product, and the source it duplicates
  is predictable.** 37 of V–Z's 82 resolved findings were already carried, nearly
  all of them by the **Modern Architecture and Landscape Design statement** —
  every Wurster house, the whole Wurster, Bernardi and Emmons list, the Diamond
  Heights houses — and by the **Russian Hill inventory**, which had the Wright,
  Rushforth and Cahill flats house by house. The rule from D–F holds for the
  end of the alphabet too: *a citywide biography of a prolific practitioner
  overlaps the statement devoted to that practitioner's period almost
  completely.* Run `--overlap` and the name-and-date scan before extracting a
  long twentieth-century list, not after.
- **The collection contradicts itself across volumes, and this run found three
  more.** 678 Green Street is Fugazi Hall, credited to Italo Zanolini in 1912 by
  V–Z and by the North Beach survey, and listed among Louis Traverso's buildings
  at 1914 in S–U. 4 Columbus Avenue is Charles Paff in 1907 in P–R and Italo
  Zanolini in 1916 in V–Z. 2701 Van Ness Avenue is Herman C. Baumann in 1929 in
  an earlier volume and Douglas D. Stone in 1930 in S–U. 2166 32nd Avenue is the
  Golden Gate Investment Company in one volume and Samuel Young with Charles O.
  Clausen in another. All four were stated in the page's `unknowns` and none
  adjudicated. *Eight volumes written entry by entry will disagree with each
  other; the disagreement is the page's to carry.*
- **An entry's undated list is a decline list.** Enid Sales's fourteen Western
  Addition rehabilitations, the Stoneson sales office, Ernest Wertheim's Harper
  Group office and John Schlenke's "298 Berkeley Way (owner)" all carry an
  address and no year. Nine were resolved and every one declined: a page can name
  an architect with no year, but it cannot carry an undated rehabilitation. *An
  entry whose whole list is undated will produce findings and no pages; record
  them, decline them, and do not seed the pages.*
- **A street the register does not hold is not always bad OCR.** V–Z gives
  William Wurster a 1939 residence at "30 Craigmont Drive". EAS holds no
  Craigmont anything in the city, and no plausible neighbour (Crestmont Drive has
  no number 30). Left unresolved rather than corrected to the nearest-looking
  street.
- **This is the first volume in the collection `pacific-heights` did not lead.**
  S–U's largest directory is `sunset-parkside`, on the strength of two merchant
  builders — the Gellert brothers' Standard Building Company and the Stoneson
  brothers — whose numbered work is all in the Sunset. The letter volumes are not
  a random sample of the city; a volume's neighbourhood profile follows whichever
  practitioners its letters happen to catch.

### What volumes M–O and P–R added

- **The declines are now the majority result on a downtown-and-North-Beach
  volume, and `--overlap` alone does not find them.** 115 of the 399 resolved
  findings across the two volumes were declined, 98 of them because a
  neighbourhood survey had already documented the building. The wording scan
  flagged 105 and the name-and-date scan 11 more, but **the wording scan's score
  is not the signal** — a one-line credit like "Designed by architect Louis
  Mastropasqua" scores 50% against a page that already says exactly that, and
  scores 50% again against a page that says nothing of the kind. Read the page,
  not the percentage: dump each flagged page's existing `historical_record`,
  `building` and `sources` and decide from that. Doing it that way took one pass
  and caught every duplicate; sorting by score would have missed the 40% ones.
- **A prolific architect's whole list can be a duplicate.** Conrad Meussdorffer's
  41 addresses, Perseo Righetti's 14 and John Porporato's 13 are nearly all
  already on their pages from `north-beach-context-statement`,
  `russian-hill-context-statement` and `large-apartment-context-statement`,
  which give the same year and usually more. The rule from D–F and G–I about
  builders holds for architects too, and it is strongest in North Beach and on
  Russian Hill: **before extracting a long list, check whether a neighbourhood
  survey of that neighbourhood is already in the register.**
- **A second credit for the same building is an addition, and this collection
  contradicts itself across volumes.** Four buildings here already carried a
  different architect: the Swedenborgian Church (A. Page Brown vs Maybeck), the
  Standard Oil Building (George Kelham vs Benjamin McDougall), the Emporium
  (Lansburgh 1908 vs Pissis 1896) and Temple Emanu-El, which now carries
  Bakewell, Lansburgh and Maybeck from three different volumes. Each was
  published as a short "also credited to…" entry with the disagreement stated in
  `unknowns`, never adjudicated. **The Van Ness auto showroom is the collection
  disagreeing with itself in one run:** Maybeck's entry dates it 1926 and Powers
  and Ahnden's 1927, for the same building.
- **An undated piece of *work* now has nowhere to go, and that is a decline.**
  `check.py` warns on a published finding with no date, because a dateless
  timeline row renders as "unknown". An undated *design* credit still goes to
  the `building.architect` or `building.builder` spec row with no timeline entry
  — say so in `publish.note`, which is what clears the warning. But an undated
  remodel, restoration or firm office fits neither: seven were declined here for
  exactly that. This supersedes volume G–I's note that such credits "keep a
  dateless timeline entry".
- **A spec row you did not write is not a fact you published.** Four findings
  came back marked published having changed nothing: the page already carried
  the same architect or builder under a slightly different spelling, so the
  `if not already set` guard silently did nothing. **After writing, check that
  every published finding left either a timeline entry or a spec row on its
  page**; the ones that left neither are declines.
- **`--area-from-nhood` named three directories the site does not use**, and
  each needed a different answer: Lone Mountain/USF is the site's
  `lone-mountain` again (D–F found this too); Presidio, for two Pacific Avenue
  houses at the Presidio wall, is the site's `presidio-heights`; and Financial
  District/South Beach splits by street — Sutter and Montgomery to
  `financial-district`, Kearny and Geary to `union-square`, The Embarcadero to
  `south-beach`, in each case where the site's other pages on that street
  already sit.
- **Four of the pages were on `scripts/render-backlog.txt`, and rendering them
  destroyed hand-written content** — a lead paragraph, the tag row, a permit
  note, an `unknowns` paragraph and a Hittell citation, on 400 Montgomery Street
  alone. Restore, then hand-edit: insert the `<li class="vtl-item">` at the head
  of `<ol class="vtl">`, drop the "Permit history" section head the renderer
  drops once a page has a historical record, add the `<li>` to the Sources
  footer and the Architect row to the "At a glance" `speclist`. Intersect the
  render list with the backlog *before* the bulk render, not after.
- **An index entry is still not a promise of a biography, and the reverse is
  also true.** Arthur Francis Rousseau heads the P–R R index with no entry
  anywhere in the volume — the trap J–L hit with Alfred Henry Jacobs. Powers and
  Ahnden is the mirror image: a full entry the P index never lists. Count the
  headings, not the index, in both directions.
- **The roll-year check reproduced the A–C distribution a third time.** Of 99
  published pre-1910 findings with a roll year, 25 match the source's year
  exactly, 54 fall within three years and 83 within ten — the same shape as
  A–C's 30/53/78 of 89 and D–F's 84/134/158 of 177. Seventeen have a specific
  roll year more than fifteen years later; the nine where the record names the
  building got a construction-date disagreement, the eight bare addresses got
  the "may not be the one standing" caution, per the J–L rule.

### What volume J–L added

- **An index entry is not a promise of a biography.** Alfred Henry Jacobs heads
  the J index and the volume carries no entry for him at all — no heading, no
  narrative, no project list. Check the index against the headings before
  reporting a volume's entry count, and don't go looking for a biography the
  document only names.
- **The volume misfiles at least one out-of-city address into a San Francisco
  list.** Under Lansburgh, "Hotel Senator, 1121 L Street, 1924" sits in
  "Projects in San Francisco"; the Hotel Senator is in Sacramento and San
  Francisco has no L Street. It was not extracted. Read the "Projects in San
  Francisco" list as a claim rather than a guarantee — a street the city does
  not have is the cheap tell.
- **Two collaborators on one building is an addition, not a duplicate.** Temple
  Emanu-El's page credited John Bakewell Jr.; this volume credits G. Albert
  Lansburgh for the same 1926 building, and the War Memorial page credited
  Bakewell and Brown where the volume credits Lansburgh. Both are real —
  Lansburgh was the associate — so the finding is published alongside rather
  than declined, and neither credit adjudicates the other. `--overlap`'s
  name-and-date scan will not flag these, because the name is different; the
  wording scan flags them at a low score and the decision is yours.
- **The demolition caution needs the building's name as well as the roll year.**
  Refining the rule volume G–I fixed: even a *specific* later roll year is not
  proof, because a major alteration re-dates a parcel. 225 Bush Street is the
  Standard Oil Building of 1922, extant and well known, and the roll says 1948.
  So state the caution only where the record gives a bare address with no
  building name; where the source names the building, the name is evidence that
  the building described is the one standing, and a construction-date
  disagreement is the honest form. Two of this volume's four candidates moved
  that way.
- **This volume's overlap is thinner than G–I's and lands elsewhere.** 14
  declines against G–I's 30, and none of them a builder's model home: J–L is an
  architects' volume again, and its duplicates are the famous buildings — the
  Palace Hotel, the Sunset branch library, the Bush Street Temple — that a
  neighbourhood survey or a styles statement reached first.

### What volume G–I added

- **The letter volumes are not the same mix, and this one is a builders'
  volume.** A–C and D–F are architects' volumes; two-thirds of G–I's addresses
  come from five builder entries — Galli, Harrington, Heilmann and the two
  Hinkels — and one of them, Raymond Galli, prints thirty-six lines. The
  consequence is the overlap: **twelve of the thirty declines are Galli model
  homes the Sunset builders statement had already documented one by one, with
  the month of the show as well as the year.** Volume D–F's lesson holds and
  hardens — *a citywide biography of a prolific builder overlaps a neighbourhood
  survey of that builder almost completely, and the survey usually says more* —
  so on a builders' volume run `--overlap` **before** deciding what to write,
  not after.
- **The reverse date check needs a floor, and 1900 is it.** See "What we've
  learned the hard way" in [../LESSONS.md](../LESSONS.md): the roll's 1900 is
  where the assessor files the nineteenth century, 21% of every page on the
  site, so a mechanical "roll year more than fifteen years later" test called
  seventeen extant buildings demolished — the whole Hinkel row and a designated
  landmark among them. On this source the check is worth keeping and worth
  gating on a *specific* later year.
- **A figure caption is sometimes the only place a number appears.** Two
  entries — Henry Horn's split-level tract "on Rivera Street and 33rd Avenue"
  and Lester Hurd's list, which is a bare cross-reference to Masten & Hurd —
  give no street number at all in their text, and the illustration beside them
  does: 2331 Rivera Street, 98 Saint Francis Boulevard. Both were taken at
  `confidence: medium` with the caption named in `extra`. Read the captions
  before concluding an entry yielded nothing.
- **Where a firm entry and a partner entry print the same list, the firm entry
  is the fuller one.** Wayne Hertzka's list and the Hertzka & Knowles list share
  nine buildings; the firm's adds the Jack Tar Hotel, the Holiday Lodge and the
  Empire Hotel and drops none. Record from the firm entry and check the
  partner's only for what it adds.
- **The volume hedges its own addresses and the hedge has to survive.**
  "Holiday Lodge Motor Hotel, possibly 1901 Van Ness Avenue" is the source's own
  uncertainty; it was recorded at `confidence: low` and then declined by the
  resolver anyway, because EAS has no 1901 Van Ness. Record the hedge, never
  quietly drop it.
- **An undated credit belongs in the spec row unless the credit is not about the
  building.** Five findings here carry no year. Two are bare design credits and
  went onto pages as `building.architect` with no timeline entry, which is the
  shape the runbook asks for. The other three are *work* — a façade remodel at
  220 Battery, a reconstruction at 1022 Powell, a share in the Stock Exchange
  Luncheon Club interior at 155 Sansome — and a spec row would read as "this is
  the building's architect", which is false. Those keep a dateless timeline
  entry and no spec row.

### What volume D–F added

- **The letter-range volumes are not the same size, so budget per volume, not per
  document.** A–C is 118 pages and 73 biographies; D–F is 56 pages and 35. The
  per-page density is the same (4.6 mentions a page against A–C's 4.3), so the
  page count of the PDF is a good estimate of the yield before you read a word.
- **The name-and-date scan catches duplicates the overlap tool misses, and it is
  where most of this volume's declines came from.** `check.py --overlap` compares
  wording, and flagged 20; a scan that matched the *practitioner's surname* plus a
  date within two years against every other source already on the page flagged 35
  more, almost all of them Henry Doelger's Sunset model homes and the North Beach
  builders that `sunset-builders-hcs` and `north-beach-hcs` had already
  documented. **Run both before publishing a builder-heavy volume.** A citywide
  biography of a prolific builder overlaps a neighbourhood survey of the same
  builder almost completely, and the neighbourhood survey usually says more.
- **"The volume records…" is the phrasing trap this source invites, and it reached
  50 descriptions before it was caught.** A biography's facts are naturally
  hedged — *the volume gives no year*, *records it as demolished*, *dates it 1929
  in the list and 1923 in a caption* — and hedging in the extractor's voice
  becomes a page body naming its source, which the runbook forbids. State the
  fact ("Since demolished", "Dated 1929, though 1923 is also given"), or drop the
  hedge and let `date_precision` carry it. Check every published description for
  the word *volume* before you commit.
- **An undated credit is not automatically a decline — `building.architect`,
  `building.builder` and `building.developer` are real components.** Nine undated
  design credits went onto pages as spec rows with no timeline entry, which is
  the right shape: a page can say who built it without claiming when. Only
  decline where no spec row fits either, as with an undated landscaping credit on
  a Golden Gate Park parcel.
- **`--area-from-nhood` flagged four analysis neighborhoods this site has no
  directory for**, and each needed a different answer: Lone Mountain/USF is the
  site's `lone-mountain` under another spelling; Lincoln Park went to `seacliff`,
  where every other El Camino del Mar page already sits; McLaren Park went to
  `excelsior`, which already holds Amazon, Moscow, Russia and Silver; Twin Peaks
  went to `castro`, which already holds Twin Peaks Boulevard, Clarendon Avenue
  and Crown Terrace. The flag is doing its job — do not take its slug as the
  answer.
- **The parcel decides the page here too.** 3555 Cesar Chavez Street resolved to
  a parcel the assessor records as 3501–3615, so the seeder made one page at
  3501 and the finding's path was wrong until it was corrected. Cross-check every
  resolved path against the manifest's lowest number after seeding.
- **The roll-year check reproduced A–C's distribution, which is the evidence the
  addresses are today's addresses.** Of 177 published findings with a roll year,
  84 match the source's year exactly, 134 fall within three years and 158 within
  ten. Eight have a roll year more than fifteen years later and were published
  with the disagreement stated, never adjudicated.

## The Early Residential Development theme study

- **What:** *Theme Study: Early Residential Development in San Francisco,
  1848–1899*, by ICF for SF Planning — submitted June 2021, adopted 3 September
  2025. 75 pages. Issue #79. The single-family subcontext of the citywide
  Residential (1848-1989) context: how the city's first housing was built, what
  it looked like, and how to evaluate a surviving example.
- **Access:** the M-Files vault again, and the REST content hash is once more
  the `SharedLinks.aspx` page's own `accesskey` —
  `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/647bf691ec66d716eeec9729114a47062fc8e1147efa8ea10f88037f2e3e883b/content`
  — while the `SharedLinks.aspx` form is what a page cites. `pdftotext -layout`
  gives clean text; no OCR involved.
- **Shape:** no inventory table, no APN anywhere, no survey results. Appendix A
  is maps and contributes no addresses. **Every numbered address is in a figure
  caption**, and the captions are set in ALL CAPS — a case-sensitive grep for
  `[A-Z][a-z]+ Street` finds four addresses in this document and misses twenty.
  Two seams: the illustrated style examples in section F, and the
  criterion-by-criterion worked examples in section G, which are the densest
  part because each one pairs an address with a date, a style and an
  eligibility finding.
- **It overlaps the Early Settlement Era Styles statement almost completely.**
  Seven of the 26 addresses were declined as duplicates, and six of those seven
  were already carrying an `early-settlement-era-styles-context-statement`
  panel saying the same style and the same year. The two documents are siblings
  covering the same period from different angles; **check
  `check.py --overlap` and then read every existing `historic_survey` panel
  before writing**, because the wording scan caught only one of the seven.
- **Its dates disagree with the roll far more often than they agree.** Twelve of
  the eighteen published facts carry a `completed_conflict`, and ten of those
  are against a roll year of exactly 1900 or 1906 — the roll's placeholders for
  a building older than its records. These are claims about one building and one
  event, so they are stated; they are not the Modern & Postmodern case of a
  statement dating a later addition.
- **It contradicts itself and its siblings on two points worth knowing.** It
  places 325 Wayland Street "in Noe Valley" when the parcel is in the Portola,
  and it spells the Bayview folk-Victorian at 1547 Oakdale Avenue the "Hottell
  House" where the BVHP Area B survey and the styles statement both have
  "Hittell". Neither was published.
- **Verified:** 2026-08-31 (Early Residential Development: read all 75 pages of
  the adopted PDF, which is the whole document — preface, preparers,
  introduction, methodology, the five-part historic context, architectural
  characteristics and styles, evaluation criteria and bibliography. 26
  numbered-address mentions, one per distinct address, all 26 resolved to a
  parcel, 18 published on 18 pages, 8 declined. Nothing outstanding.)

## The SoMa Filipino heritage addendum

- **What:** *San Francisco Filipino Heritage: Addendum to the South of Market
  Historic Context Statement*, by Page & Turnbull for SF Planning, final report
  13 March 2013. 98 pages. Issue #67. A cultural rather than architectural
  statement: how a Filipino community formed in Manilatown and Japantown before
  the war and south of Market after 1965, and what of it survives.
- **Access:** the only one of these documents not in the M-Files vault. A plain
  PDF on `default.sfplanning.org`, which is both the fetch URL and the form a
  page cites. `pdftotext -layout` is clean.
- **The densest thing in it is the city directories.** The narrative reads
  directories year by year, so it puts a named organisation or business at a
  numbered address on a dated line over and over — sixteen Manilatown
  storefronts on Kearny and Jackson in one paragraph, a dozen pre-war
  associations in another. This is the shape to look for in a cultural
  statement: not an inventory table but a directory transcription inside the
  prose.
- **It also has a real inventory table**, pp. 38–39, with a name, an address, an
  assessor's block and lot and a date of origin for each of 22 addressed rows.
  The printed block and lot are worth recording: the resolver's own parcel
  cross-check came back 25 exact, 6 re-lotted since and **0 on another block**,
  which is the evidence that the addresses are today's.
- **Half the community it documents was demolished.** 26 of the 33 unresolved
  findings are addresses EAS no longer has — most of Manilatown's Kearny Street
  row, the pre-war association addresses on Market and Sutter, the Japantown
  church. That is the subject of the document showing up in the resolution
  rate, not a failure of it. Where a Kearny Street number does survive, several
  historic storefronts land on one modern parcel; publish them as one combined
  entry rather than three near-identical lines.
- **The Central SoMa statement got here first, and says some of it in the same
  words.** Ten findings were caught by the wording scan and thirteen declined
  in the end, nearly all on pages already carrying
  `central-soma-context-statement` — the Gran Oriente's South Park properties,
  the Eimoto Hotel, the Filipino Education Center at 111 Clara Street, the Mint
  Mall's ground floor. The Central SoMa survey area covers most of this
  document's subject. **Read the target page before writing anything into
  SoMa.**
- **Appendix B is a different document reprinted whole** — the Western SoMa
  Citizens Planning Task Force's 2011 draft — and its own Appendix 3 is a
  46-row survey table with a block and lot on most rows. It is tempting and it
  is unreliable: the column headed YEAR BUILT carries the year a *use* began
  for every row after about 1960 (1980 against the street renamings, 1985
  against a bookshop), and the addresses are error-strewn in a way the report
  body is not — `11133 Howard St` for 1137-1139 Howard, `1065 Folsom St` for a
  park the report's own table puts at 55 Sherman, `88 8th St` for the Delta
  Hotel the report puts at 88 6th. **It contradicts the report's own table and
  loses**: its row putting the old Saint Joseph's Church at 1301 Howard Street
  was published and then withdrawn — 1401 Howard is the parcel carrying the
  Article 10 landmark, and 1301 is an industrial building of 1915.
- **Appendix A, the oral histories, yields nothing and that is the correct
  outcome.** Sixteen interview summaries, all of them about where people lived,
  worked and went to school. The privacy limits bar it, and every building they
  name is named in the report body too.
- **The appendix table's YEAR BUILT column is the assessor's build year, and
  the asset beside it is a 2011 use. They are not one dated event.** This is the
  thing that cost a correction. Of the fifteen pre-1960 rows in this batch whose
  parcel carries a 2025 roll year, **twelve match the roll exactly** — 88 Fifth
  1900, 375 Seventh 1906, 106 South Park 1907, 865 Market 1908, 953–957 Mission
  1916, 1201 Howard 1917, 25 Russ 1927, 118 Sixth 1928, 551 Minna 1946, 366
  Clementina 1949. The column carries no information the page does not already
  print, and the use printed beside it — a child care centre, a bookshop, a
  senior club — is where the survey found it in 2011, with no date of its own.
  Publishing the pair as one event puts a 2011 tenant at the building's
  construction date: PR #199 did it five times, and this run withdrew all five
  (366 Clementina, 543 Natoma, 25 Russ, 865 Market, 88 Fifth). **Every pre-1960
  row of this table is a decline.** The post-1960 rows are usable, but check the
  roll first — 50 Rizal's 1979, 705 Natoma's 1994 and 539 Minna's 2000 are build
  years too, and only a year the roll does *not* carry reads as the year a use
  began.
- **The table writes 8th where it means 6th.** `88 8th St` on block 3703 is the
  Delta Hotel at 88 Sixth, and `83 8th St` on block 3704 is the Filipino senior
  club the report's own body puts at 83 Sixth. Both blocks carry Fifth and Sixth
  Street parcels and no Eighth Street at all, so the printed block catches it
  every time. Neither was converted on the pattern — a systematic error is a
  reason to distrust a row, not a licence to rewrite it.
- **Verified:** 2026-09-01 (SoMa Filipino heritage: read all 98 pages of the
  final PDF, which is the whole document, including Appendix A's oral history
  summaries and Appendix B's reprinted 2011 task force draft with its three
  appendices, whose Appendix 3 survey table is now read in full. 153
  numbered-address mentions on 145 distinct addresses, 111 resolved to a parcel,
  73 published on 63 pages, 38 declined, 42 unresolved — 26 of those addresses
  EAS no longer has. Nothing outstanding. The second pass over the appendix
  table added 33 findings and published 2 of them — the Manila Meat Market's
  1982 date at 987 Mission and the Mercury Lounge's 1985 date at 1582 Folsom —
  and withdrew five entries the first pass had dated by the YEAR BUILT column.
  Eleven rows of the table carry no street number at all: the five 1980 street
  renamings, two murals, a community garden on Lapu Lapu Street and four street
  festivals.)

## The Clubs and Social Halls statement

- **What:** *Citywide Historic Context Statement: Clubs and Social Halls
  (1848–1989)*, by Page & Turnbull for SF Planning, final 3 June 2026. 53 pages.
  Issue #69. A theme of the Creative and Cultural Life context's Social Spaces
  sub-context: social halls and cultural centres, benevolent and mutual aid
  societies, recreational and athletic clubs, private social clubs, and masonic
  and fraternal orders.
- **Access:** the M-Files vault, via the `external/link.ashx` download URL the
  issue carries; a plain `curl` gets the PDF and `pdftotext -layout` is clean.
  Born-digital, no OCR.
- **It is the densest citywide theme this project has read, per page.** 51
  numbered-address mentions in 53 pages, and half the document is evaluation
  framework carrying almost none of them. The reason is the house style: a
  building, its year, its architect and the organisation it was built for
  arrive in one parenthesis — *"the San Francisco Italian Athletic Club (1620
  Stockton Street, built in 1935, designed by John A. Porporato)"* — and the
  figure captions repeat the same four facts for the illustrated examples.
  **A theme study about an institution is denser than a theme study about a
  building type**, because the institution has to be placed somewhere.
- **Grep will miss a fifth of it, and the misses are systematic.** Every address
  sits inside a parenthesis in running prose or in a figure caption, and the ones
  a capitalised-street-name pattern loses are the numbered streets and avenues:
  2700 45th Avenue, 3543 18th Street, 2850 19th Avenue. Read the document.
- **The footnote-marker trap does not bite here, but it had to be checked.** The
  statement is born-digital with numbered footnotes, which is exactly the
  configuration that manufactured eleven phantom addresses in the LGBTQ
  statement. All 51 numbers were checked against the character before them and
  none turned out to be a reference marker — the difference is that this
  document's footnote numbers land after punctuation, not inside a sentence
  that continues.
- **Its overlap is with the architect biographies, not with a neighbourhood
  survey.** Twelve of 29 findings on pages that already existed were flagged, and
  the duplicates were nearly all `architecture-preservation-professionals-biographies`
  — the same building, the same year, the same architect. What this statement
  adds where they collide is the *client*: the page had "Marines Memorial Club,
  designed by Bliss & Faville, 1927" and not that the building went up in 1926
  as the Western Women's Club. **On a theme study organised by institution,
  the fact worth keeping after an overlap is who the building was built for.**
- **Golden Gate Park and the waterfront are where the addresses die.** EAS
  carries twelve numbered addresses on the whole of John F Kennedy Drive, and
  neither the Model Yacht Club's 1217 nor the Angling & Casting Club's 1232 is
  among them; Jack London Alley has 2 and 98 and nothing between. Five of the
  eight unresolved findings are this — a real building at an address the city's
  registry does not carry — and one, 430 Pine Street, is a demolition the
  statement records itself.
- **The two filing rules disagreed on nine of 45 findings, and the tie-breaker
  was the site's own street directories.** `--area-from-nhood` and proximity
  split on 3249 Mission, 596 Athens, 2850 Alemany, 500 Jefferson, 1000
  California, 855 Sacramento and 400 Post. Four went to the analysis
  neighbourhood because the street had one page or none; three stayed with
  proximity because the site had already settled the block — 855 Sacramento
  sits among 816, 875, 883, 891 and 956 Sacramento, all filed under `nob-hill`,
  though the assessor calls the parcel Chinatown and the page's own description
  says "in the Chinatown Historic District". *Where the site has settled a run
  of numbers, follow it and record the disagreement; the alternative is one
  block of one street split across two directories.* Spofford Street already is
  — five pages under `north-beach`, seven under `chinatown` — which is issue
  #201's subject, and 36 Spofford was published to the page that exists.
- **The privacy pass found one name and it came in through `per`.** The seeder
  pulled `superseded appl. #8406166 per don lim` onto 44 Page Street. The
  filter's `per`-plus-two-lowercase-words rule flagged it in the raw permit
  text of the pages this run wrote, which is where the check has to happen —
  `seed_pages.py names` reports nothing once the pages exist.
- **Verified:** 2026-09-01 (Clubs and Social Halls: read all 53 pages of the
  final PDF, which is the whole document — preface, contributors, introduction,
  methodology, the historic context, the five themes, architectural
  characteristics and styles, the evaluation criteria for each theme and the
  bibliography. 51 numbered-address mentions on 50 distinct addresses, recorded
  as 53 findings; 45 resolved to a parcel, 38 published on 41 pages, 7 declined,
  8 unresolved. 14 pages seeded. Nothing outstanding.)

## The Modern Architecture and Landscape Design statement

Mary Brown, San Francisco Planning Department, *San Francisco Modern
Architecture and Landscape Design 1935-1970 Historic Context Statement*,
adopted 12 January 2011, 330 PDF pages. Source id
`modern-architecture-context-statement`. Fetched and cited at
`http://sfplanninggis.org/docs/Historical_Context_Statements/Modern%20Architecture%20Context%20adopted%20Jan%202011.pdf`
— a plain PDF on `sfplanninggis.org`, not the M-Files vault, so no `accesskey`
dance. **Printed page = PDF page − 4** through the whole body; the four
appendices restart their own numbering.

- **This is the densest single document in the register, and the density is in
  the back.** 521 numbered-address mentions, 466 findings. The narrative
  chapters yield steadily, but three quarters of the harvest is in Chapter 9's
  per-architect *Projects in San Francisco (1935-1970)* lists (printed pp.
  211-290), Appendix B's table of additional Modern architects, and Appendix D's
  reprint of the Northern California Docomomo inventory. **On a statement with a
  biographies chapter, read the project lists before the narrative** — the
  narrative describes a dozen buildings at length and the lists name two
  hundred.
- **Appendix C is a client list and yields almost nothing.** William Wurster's
  and WBE's projects are listed by client name with no address at all; the
  document says outright that further research is required to determine where
  the projects are. Four addresses in ninety-odd pages of table, and the
  column that identifies each row is barred by the privacy limits.
- **Thomas Church's garden list is a hundred and twenty-three addresses behind a
  hundred and twenty-three client names.** Printed pp. 274-277 give client,
  address and year for every San Francisco residential garden the office
  recorded. The client is a resident or owner and is dropped at extraction; what
  survives — address, year, and the landscape architect — is a real fact and
  the largest single block of findings in the batch. Its "Year Built" column is
  the year of *Church's work*, not the house: a third of the entries fall
  outside the 1935-1970 period and several are in the 1970s, which no Pacific
  Heights mansion's construction year could be.
- **There is no `landscape_architect` spec row, so a landscape credit has to be
  dated to publish.** `building.architect`, `.builder` and `.developer` carry an
  undated credit; nothing carries an undated garden. The undated half of the
  Church list is a real finding with nowhere to go on the page.
- **This statement contradicts itself more than any other in the register, and
  it does so between the narrative and the appendices.** The same building
  appears with two street numbers (the Grand Theater at 2665, 2671 and 2761
  Mission Street; the Lakeside Medical Center at 2501-2515 and 2105-2115 Ocean
  Avenue; the International Building at 601 and 610 California Street; Samuel
  Gompers Trade School at 110 and 106 Bartlett Street), with two years (the
  Cowell House, the Darling House, 2870 Pacific Avenue, 3095 Pacific Avenue),
  and occasionally with two architects. **Read the appendices against the
  narrative before writing a year to a page**, and put the disagreement in
  `unknowns` rather than choosing.
  **The landmark table on printed p. 16 is where this bit hardest:** it puts
  the Crown Zellerbach Building (No. 183) at 590 Market Street, which EAS
  files on the Hobart Building next door, and the entry sat on the Hobart's
  page from #205 until #380 moved it to 1 Bush Street — the address the
  narrative and Chapter 9 both give. Resolve that table's rows on the
  landmark number (97yj-54sx), not the street number.
- **Its overlap is with the architect biographies, not with a neighbourhood
  survey.** The `architecture-preservation-professionals-biographies` collection
  covers many of the same practitioners, and where both name the same architect
  and the same year the second entry adds nothing. Run
  `check.py --overlap` before writing: on this batch it flagged the duplicates
  by wording at 100% because both descriptions are the same shape — "a house of
  1954 by Campbell & Wong".
- **Two of the resolver's analysis neighborhoods are not directories.** The
  familiar `Financial District/South Beach` split, and `Twin Peaks`, which the
  site files under `castro`. `presidio` and `lone-mountain-usf` also came back
  and are not directories either; the fix in every case is the directory the
  site already uses for that street.
- **Three streets the statement names are not in the city's registry, and only
  two of them are recoverable.** *Phelan Avenue* was renamed **Frida Kahlo Way**
  in 2018 with the numbers carried over, so 50 Phelan Avenue is 50 Frida Kahlo
  Way and City College's parcel. *Molino Drive* is **Molimo Drive** — one letter,
  the right street type, and 463 exists. *Craigmont Drive* is not recoverable:
  30 Cragmont Avenue exists, but the spelling and the street type both differ
  and the record gives no cross street, so it stays unresolved.
- **92 findings had no year, and a timeline entry dated "unknown" is a defect.**
  A page's timeline is date-ordered; an undated entry rendered a row reading
  `unknown` above the 1930s. Fourteen of them carried as a spec row —
  `building.architect`, `.builder`, `.developer`, `.name` — and the other
  seventy-eight had nowhere to go and were declined. **Decide before publishing
  whether an undated finding has a spec row that will take it**, because the
  renderer will not stop you writing it into the timeline.
- **The privacy pass found one name and it came in through `per` again.**
  `demo note per inspector kevin birmingham` on 2430 Vallejo Street. As with the
  Clubs and Social Halls run, `seed_pages.py names` reports nothing once the
  pages exist, so the check has to run over the raw permit text of the pages the
  run wrote. Filter the flood the `tenant` keyword produces and read what is
  left: 381 descriptions were flagged, 33 fragments survived narrowing, and one
  was a person.
- **Verified:** 2026-09-01 (Modern Architecture and Landscape Design: read all
  330 PDF pages — the ten chapters, the bibliography and all four appendices.
  Three scans over every page for named streets, abbreviated street types and
  ordinal-numbered avenues found **521 numbered-address mentions**, recorded as
  **466 findings**; 418 resolved to a parcel, **273 published on 268 pages**,
  145 declined, 48 unresolved. 240 pages seeded, of which 177 carry a fact from
  this statement and 63 carry only the city data the seeder writes. **38
  disagreements the statement has with itself are stated on pages and 23
  construction dates disagree with the assessor.** Of the 145 declined, 78 have
  no year and no spec row that carries an undated credit, 62 duplicate a credit
  and year the page already carried from another source — nearly all of them
  the `architecture-preservation-professionals-biographies` collection, 4
  resolved to parcels with no row on the 2025 secured roll so no page could be
  seeded, and 1 is the second address of a corner building whose parcel already
  carries the fact. Of the 48 unresolved, 32 are addresses EAS no longer holds, 12 are
  condominiums, 3 are ranges now split across parcels, and 1 is Craigmont Drive,
  a street the registry does not carry. Coverage note: this document is read in
  full and nothing in it is outstanding. It is the parent of the Modernistic
  Styles statement, which is an addendum to it, and overlaps the Modern &
  Postmodern styles statement and the professionals biographies heavily.)

## The sexual-identity subcultures statement (2004)

- **Shape of the yield.** 23 pages, of which the narrative carries very little
  and the appendices carry almost everything. Three seams:
  - **The footnotes, not the prose.** The narrative names a bar and the
    footnote gives the number and the years. A reader who skips notes 4–17 gets
    a handful of addresses instead of forty.
  - **Appendix C, p. 17** — 21 North Beach bars and restaurants 1933–1965, each
    with an address and a date range.
  - **Appendix D, p. 18** — the key to a South of Market site map 1960–1993:
    67 numbered locations carrying about 140 separate dated business
    tenancies. The densest single page in this register.
  - Appendices A, B, E and F yield nothing. E is a schematic of 16th Street
    with venue names and no numbers; F is a numbered Tenderloin site map whose
    key was **not reproduced with it**. G lists five landmarks by name only.
- **Pages 17–20 have no text layer at all.** `pdftotext` returns the appendix
  heading and stops. The appendices were read as rendered page images —
  `pdftoppm -r 400 -png -x -y -W -H` to crop a column at a time, then read the
  crop. This is the first document in the register that had to be read this
  way, and it is where the whole yield was.
- **Cautions:**
  - It contradicts itself three times and none of the three is resolvable from
    the document: California Hall is 600 Polk in the narrative and 625 Polk in
    the church list; the Society for Individual Rights is 67 Sixth Street in one
    footnote and 83 Sixth Street in another; Mona's 440 closes in 1948 in
    Appendix C and 1949 in footnote 5.
  - **Appendix C is a duplicate of a batch already published.** The North Beach
    survey put Boyd's same list of 21 bars on the same pages with the same date
    ranges. 19 of the 21 were declined. Run `check.py --overlap` before writing
    a line of a document whose appendix is somebody else's list.
- **Verified:** 2026-09-01 (Sexing the City: read all 23 pages — narrative,
  footnotes and all seven appendices, the four scanned ones as page images.
  **188 findings**, 149 resolved to a parcel, **115 published on 63 pages**
  (29 created), 33 declined, 39 unresolved, 1 rejected. Of the 33 declined,
  32 are facts the pages already carried from a neighbouring statement — 19 of
  them Appendix C against the North Beach survey — and 1 is a parcel with no
  2025 roll row, so no page could be seeded. Of the 39 unresolved, 24 are
  addresses EAS no longer holds, 6 cannot be joined to a parcel, 5 are
  condominiums, and 1 is 12 Adler Place, a street the registry does not carry
  under that name. Coverage note: this document is read in full and nothing in
  it is outstanding.)

## The counterculture statement (2024)

- **Shape of the yield.** 133 pages, no inventory table, no APNs, no survey
  results — and about 100 real addresses, spread evenly through the narrative,
  the figure captions, the footnotes and the evaluation guidelines at the back.
  The guidelines section repeats and sometimes corrects addresses given
  earlier: the Avalon is 1268 Sutter in the narrative and 1244–68 Sutter in the
  guidelines, and the second is right.
- **It marks every address `(extant)` or `(demolished)`, and that is worth
  more than an inventory table.** 18 of its addresses are marked demolished.
  Those are `rejected`, not unresolved: the number still resolves to a parcel,
  and publishing against it would attach a 1967 fact to whatever was built
  afterwards. Per the precedent set by the Eureka Valley and Central Waterfront
  passes, a building the statement itself calls gone is never a candidate.
- **Cautions:**
  - **Footnote markers make phantom addresses.** `pdftotext` renders the
    numbered notes inline, so `…character.195 Haight Ashbury Legal
    Organization…` grep as "195 Haight". Five of the 139 candidate strings were
    footnote numbers: 164, 195 and 405 Haight and 200 and 264 Scott. Check the
    character before every number.
  - Three self-contradictions, recorded and not adjudicated: the Fillmore
    Auditorium is 1805 Geary three times and 1806 once; California Hall is 600
    Turk in the narrative and 625 Polk in the landmark list, which are the two
    frontages of one corner building; a clothing and herbal business is 1031
    Stanyan in one chapter and 1301 in another, and EAS has no 1301 Stanyan.
  - **Privacy bites harder here than in any other statement in the register**,
    because its subject is communes and group houses. Organisations, bands,
    businesses and institutions are the fact; a household is not. One address,
    1703 Buchanan Street, was deliberately not extracted, because the only
    thing the statement says about it concerns a named individual's private
    sexual life. Notable figures already published with dates — the Grateful
    Dead at 710 Ashbury, Janis Joplin at 112 Lyon and 635 Ashbury — are inside
    the root AGENTS.md allowance and the repo already carries them from the
    celebrity guides; this statement upgrades a hedged guide claim to an
    adopted city document.
  - **Four of its pages are on `scripts/render-backlog.txt`** — 635 and 710
    Ashbury, 112 Lyon and 2400 Fulton, the celebrity-residence pages — and the
    bulk render flattened all four, dropping leads, permit histories and
    historic-district panels. Restored from git and the facts added to the HTML
    by hand. **Intersect the page list with the backlog before rendering**, as
    the runbook says; on a counterculture-era batch the intersection is not
    hypothetical, because the same buildings are the ones somebody already
    hand-wrote.
- **Verified:** 2026-09-01 (Counterculture 1965–1975: read all 133 pages —
  narrative, figure captions, footnotes and the evaluation guidelines. 139
  distinct numbered-address strings, 5 of them footnote artefacts, recorded as
  **111 findings**; 79 resolved, **72 published on 71 pages** (45 created), 7
  declined, 12 unresolved, 20 rejected. Of the 20 rejected, 18 are buildings
  the statement itself records as no longer extant and 2 are outside San
  Francisco (La Honda and Berkeley). Of the 12 unresolved, 8 are addresses EAS
  no longer holds and 4 are condominiums. All 7 declines are facts the page
  already carried. Coverage note: this document is read in full and nothing in
  it is outstanding. It overlaps the 2015 LGBTQ context statement lightly and
  the celebrity residence guides on four buildings.)

## The LGBTQ+ Cultural Heritage Strategy (2020)

- **A policy document, and the first in this register with no address-level
  content whatsoever.** 56 pages organised as three goals — well-being,
  culture, opportunity — each broken into recommended actions with benefits,
  challenges and first steps, closing with an implementation matrix of agencies
  and timeframes. It names cultural districts, institutions and public-realm
  projects and locates none of them by street number; its museum recommendation
  goes as far as "possible site locations in SoMa or Castro."
- The whole document contains **one** numbered street address, 625 Polk Street,
  in a photograph credit, for a building whose page already carries that
  history from two stronger sources.
- **The lesson is about triage, not about this document.** A *strategy* on the
  SF Planning completed list is not a *context statement*, whatever the page
  groups it with. Check the document's own structure before planning a read: if
  its chapters are recommendations rather than resources, expect nothing.
- **Verified:** 2026-09-01 (LGBTQ+ Cultural Heritage Strategy: read all 56
  pages, including the recommendation chapters, the implementation matrix, the
  acknowledgments and the photo credits. **0 findings** from 1 numbered-address
  mention. Recorded as a zero-finding batch so the document is never read for
  addresses again. Coverage note: this document is read in full and nothing in
  it is outstanding; the addresses for its subject are in the 2015 LGBTQ context
  statement and the 2004 sexual-identity subcultures statement, both mined.)

## The DPR 523 survey forms

SF Planning publishes a page of **DPR 523 survey forms** —
<https://sfplanning.org/historic-preservation-survey-forms-dpr523> — that is not
the context-statement listing and is not linked from it. 81 PDFs in three
sections: the Automotive Support Structures Survey (29), the Market & Octavia
Augmentation Survey and its Hayes Valley district forms (7), and 45 more under a
heading of "Other" which are the rest of the Market & Octavia survey area,
batched by street and number range. Read in full on 2026-09-03 as batches
`market-octavia-survey-forms` and `van-ness-auto-row-forms`.

**This is the answer to issue #115.** The Market & Octavia Historic Resources
Survey — the per-property record the 2007 context statement was written to
accompany, and which that statement does not carry — is public, and it is here.
It was not on the context-statement listing page, not in the S3 archive and not
in the M-Files vault; the three places the issue said to try were all wrong.
What found it was a web search naming "DPR 523", which returned a form at
`sfplanninggis.org/docs/DPRForms/0808018.pdf` and the survey-forms page itself.

### The access trap: the forms are inside PDF Packages

**43 of the 81 PDFs are Adobe PDF Packages.** The outer PDF is one page reading
"Multiple files are bound together in this PDF Package"; the forms are
**embedded files** inside it. `pdftotext` extracts the shell and reports one
page — the same 621 characters, 43 times, which is what a bulk text extraction
will silently produce if nobody looks at the output. `pdfdetach` gets them out:

```bash
pdfdetach -list Waller_52-201.pdf          # 3 embedded files
pdfdetach -save 1 -o "201 Waller St AB.pdf" Waller_52-201.pdf
```

553 embedded forms plus 30 standalone ones. The embedded filenames carry the
address ("201 Waller St AB.pdf"), so the package is its own index. Every form
has a clean born-digital text layer — no OCR damage anywhere in the set.

### What a form gives

- The address, and the **assessor's block and lot outright** (`0869-001`, or in
  Kostura's forms `Block 715, lots 14 thru 69`).
- A construction date **with the source it came from** — most often "SF
  Assessors Office", sometimes a building permit, a published building notice,
  a Sanborn map or a city directory. Where the source is the assessor, the date
  is the roll's date and adds nothing the page did not have.
- A California Historical Resource status code.
- On the A+B forms: architectural style, and often an architect, a builder and
  a dated construction history. Kostura's forms are the richest — John Galen
  Howard, Weeks and Day, G. A. Lansburgh, Frederick H. Meyer, George
  Applegarth — and give the building's first automobile occupant as its
  historic name.
- The **276 Hayes Valley district forms are Primary Records only** — no B
  record, so no style and no architect, just address, parcel, year and code.

**P7 is "Owner and Address", with a name on nearly every form.** It was not
extracted and must not be. Nothing else on the form is a private individual.

### Cautions

- **Two surveys, two authors, two citations.** Page & Turnbull did the Market &
  Octavia fieldwork in 2006 and Kelley & VerPlanck wrote its 2010 evaluations;
  William Kostura did the Van Ness Auto Row forms in 2009–2010 and his forms
  name his own report as their citation. Tell them apart by the recorder, not
  by the section of the listing page they sit under.
- **The date on a form is the building's, not the address's.** These are 2006
  addresses for 1880s buildings, which broke `resolve_eas.py`'s renumbering
  guard until it was narrowed — see the note in that tool.
- **Eleven parcels carry two forms.** Five are the same form twice in one
  package; six are two buildings that are one parcel today, and they disagree
  on year, style and status code. Both facts are kept, one panel each. Merging
  them adjudicates a conflict, which this module does not do.
- **`B5. Architectural Style` is often blank**, and a naive capture takes the
  label of the next field instead. A style is never the name of a DPR field.
- **A form's parcel can be retired.** 155 Hayes Street prints 0814/015, which is
  gone; its site is 0814A001, 150 Van Ness Avenue, a 423-unit building the
  assessor dates to 2018. Check the recorded parcel is still active before
  publishing a 19th-century fact to it.
- **`Van Ness Auto Row Context revised June 2010.pdf` and
  `MO_Context_Final_202007.pdf` on this page are the two adopted context
  statements**, already read as `van-ness-auto-row` and `market-octavia-hcs`.
  `archives.sfplanning.org/documents/682-MO_Context_Final_202007.pdf` and
  `.../5298-MO_Context_Final_202007.pdf` are the same 137-page 2007 statement
  again under two more numbers. Don't re-read any of them.

- **Verified:** 2026-09-03 (all 81 PDFs on the survey-forms page fetched and all
  583 per-address forms read in full: 473 Market & Octavia findings, 110 Van
  Ness Auto Row. 479 resolved, 472 published on 460 pages, 260 of which were
  seeded by this run. Coverage note: the per-address forms are finished. Three
  **district-level** records were read and not extracted, because they describe
  a district rather than a numbered address — the Hayes Valley Residential
  Historic District 523D form, its 523L update, and the Pine 1644-1670 district
  record. Each lists its contributors by address and is worth a separate pass.
  Also unextracted: the dated alterations in the 111 forms that carry a
  `B6. Construction History`, which are held in the findings files as
  `construction_history_as_recorded` and would need re-expressing one at a time
  rather than templating.)

- **Verified:** 2026-09-22 (the three district-level records named above, now
  read and extracted as `market-octavia-district-records`: the Pine Street
  Auto Shops potential district (William Kostura, DPR 523D, April 2010 — five
  buildings, each with a construction year, architect and style) and the two
  Hayes Valley Residential Historic District updates (523D, Page & Turnbull,
  January 2008, 158 new contributors; 523L, N. Moses Corrette/SF Planning, May
  2010, 273 properties in four categories — contributory new, contributory
  existing, pre-1920 lacking integrity, post-1920 non-contributing, read off
  the table's own column position rather than its printed status code, which
  disagreed with the column for 7 of 273 rows). 434 findings, 370 resolved and
  published, 1 declined as a duplicate corner-lot listing, 63 unresolved —
  mostly condominium parcels and addresses with no EAS record. This is a
  **designation**, not a **construction**, source: every category states
  whether the property contributes to an already-listed historic district, and
  `check.py --overlap` confirmed the appendix year-built rows the sibling
  `market-octavia-hcs`/`-survey-forms` batches already published make a
  construction-date reading of this table redundant — the contributor status
  is what these two records add, so it was published to a `historic_survey`
  panel (`existing_district`/`finding`), never the timeline. Two parcels
  (0807001 and 0807001A) both carry EAS's lowest number, 501 Grove Street; the
  resolver sent both to the same page, already built around 0807001, and the
  0807001A findings were caught by checking every resolved finding's `apn`
  against the page's own — see the LESSONS.md entry. The original 372
  contributors from the 1997 Caltrans survey are not listed anywhere in either
  update and are not recoverable from this document family. Learned the hard
  way: this document had already been read whole as `market-octavia-hcs`
  (425 of 496 findings published in PR #114) before this pass started; a
  stale "Remaining" line in this dossier said otherwise for three weeks, and
  the session lost a full read-and-resolve pass on the 136-page context
  statement's own two appendices before `check.py --peek` on a neighbouring
  batch caught the duplication. See LESSONS.md.)

- **Verified:** 2026-10-27 (the `B6. Construction History` of the 111 survey
  forms that carry one — 110 Van Ness Auto Row, 1 Market & Octavia — read out of
  `construction_history_as_recorded` in the two survey-form batches, one finding
  per alteration clause, as `survey-forms-alterations`. 111 histories → 102
  alteration clauses (28 histories state only the construction date the page
  already shows) → 46 resolved → 37 published on 29 pages, 9 declined as
  already on the page (the construction entries from the Van Ness context
  statement already date most two-phase buildings' additions, and 1000 Van Ness
  carries its cinema conversion from the National Register nomination — the
  form's "early-to-mid-1990s" against the nomination's 1998 is now in that
  page's `unknowns`). 56 unresolved: 40 clauses the form dates only "at an
  unknown date" or "recently", and 16 on the 14 forms whose own address never
  resolved. Learned: **Kostura's histories are mostly bounded, not dated** —
  "before 1975", "after 1982", "1950s or later". A one-sided bound is taken as the
  entry's date (the renderer sorts "before 1975" ahead of 1975 and "after 1982"
  at 1982) and the phrase is kept off the description, which would otherwise
  say the date twice. **The Van Ness context statement's construction entries
  already carry the second phase** of most two-phase buildings ("Dated 1917 and
  1925 … added the second story in 1925"), so a form's addition date is a
  decline more often than not; read the page's construction entry first. The
  Market & Octavia form for 61–69 Gough numbers its storefronts as units; the
  numbers were dropped from the descriptions. Nothing is left in either
  survey-form batch.)

- **Verified:** 2026-09-03 (South of Market Area statement: the 118-page read
  done on 2026-08-25 recovered from the abandoned branch of the closed PR #161
  and taken to publication. 155 findings, 117 resolved, 103 published on 96
  pages, 14 declined, 38 unresolved. Coverage note: the statement itself is
  finished — read cover to cover, nothing left in it. What it points at is not
  collected: the South of Market Area Plan Survey's DPR 523 forms (1,128
  properties, 165 with 523B forms, 4 district 523D forms), cited throughout as
  "attached" and absent from the PDF. That is an acquire pass, the same shape
  as #115, and a much larger yield than the statement. Learned: 22 of the 47
  findings the renumbering guard declined were confirmed by the assessor's
  `year_property_built` agreeing with the statement's date to within three
  years; the guard now reports that comparison rather than leaving the
  publisher to compute it, and `apply` now keeps a `by_hand` resolution instead
  of recomputing it away.)

- **Verified:** 2026-10-21 (South of Market survey table: all 122 pages of
  "List of Surveyed Properties, sorted by Street Address" read from
  `pdftotext -bbox` word boxes — 2,140 rows; 644 under-fifty or vacant rows
  counted and not written, 3 lost to the layout, 1,493 findings. 1,369
  resolved, every printed block agreeing with its parcel (1,300 exact, 66
  re-lotted, none on another block); 124 unresolved, 58 of them condominiums
  today (#446). 1,091 published to 1,055 pages, 318 of them seeded; 278
  declined — 253 ineligible (6Z/6L) rows with no page, which seed nothing,
  24 rows on parcels the roll says were rebuilt after the survey, and one
  vacant lot. 15 pages state in `unknowns` a survey year more than fifteen
  years from the roll's. Coverage: the table is finished; the six district
  records are next. Learned: the bottom-aligned export, the age cutoff's
  644 rows, and that the archived Planning site holds survey files the
  current site does not link — see LESSONS.md.)
- **Verified:** 2026-10-25 (`soma-district-records`: the survey's five DPR 523D
  district records read whole, 223 PDF pages. 219 findings, 190 resolved, 29
  unresolved; 124 published on 106 pages, 13 of them seeded; 66 declined — 57
  already on the page from the South of Market context statement, 6 on parcels
  the roll says were rebuilt, 3 hotel names the page could not take. New on
  the pages: 20 Sixth Street hotel names, builders and developers for the
  Bluxome and Townsend and South End warehouses, the Morgan Oyster stable at
  322 Ritch, the Austin-Western and Hercules years at 435 Brannan, Colgate's
  1925 purchase of 630 Third, the Holy Trinity Greek Orthodox dedication at
  335 7th, and architect credits on Richmond, Nob Hill and Pacific Heights
  houses from the biographies. Coverage: these records are finished; the
  South Park pre-1906 residents table is the one thing left in them. Learned:
  the context statement had already mined the designer lists, and the
  replacement-building scan was blind to pages not yet seeded — fixed in
  `check.py`.)
- **Verified:** 2026-11-10 (#556, the findings the old condominium rule held
  back, re-resolved now that a condominium is paged as a building; nothing
  new was read). The resolver would now place 543 of this source's unresolved
  findings. This pass takes the **220 that publish as dated timeline
  entries** and leaves the rest unresolved. Of the 220, 182 move to resolved:
  **117 published on 107 pages, 72 of them seeded** as condominium buildings,
  and 65 declined — 26 bare "Built as an apartment building" rows whose year
  is the assessor's, 24 about an earlier building on a parcel with no page,
  8 about a building the roll shows is gone, 4 the statement itself records
  as demolished, 2 undated credits and 1 duplicate. **The predecessor rule
  from the minutes is wrong for a survey:** a survey of 2008–2011 recorded
  buildings that were standing, and the roll dates a loft conversion to the
  year it was converted (580 Howard, 720 York, 2301 Harrison, 650 Second), so
  a construction or design fact is declined as a predecessor only when the
  roll's year is later than the survey. An occupant of 1925 at a building the
  roll dates 1980 still is one. 38 of the 220 are left unresolved: 14 whose
  page is one parcel of a multi-parcel map lot and not yet a building page
  (685 Castro, 4052 18th, 701 Frederick, 439 Greenwich, 1925 Jackson, 55
  Mason, 1 Taylor, 845 and 801 Market, 270 King, 500 Francisco, 1040 Geary,
  292 Ivy), 17 where the parcel is a redeveloped campus or the roll gives no
  year to judge by (55 Laguna and 215 Haight, 1500 Mission, 150 Eureka, 101
  Stockton and 170 O'Farrell, 501 Bay, 900 North Point, 1351 42nd Avenue, 690
  Texas, 460 Filbert, 2765 16th), 5 the seeder cannot page (15 Mallorca and
  2267 Francisco, whose lot proposal runs on into the neighbour; 374
  Chestnut; 1601 Mariposa and 685 Natoma, whose lots are not on the 2025
  roll), and 2 whose existing page does not hold the parcel (300 Spear, 810
  Van Ness). **The 216 that publish as a `historic_survey` block** were taken
  second, on Stan's rule that a survey row alone does not seed a page: 198
  move to resolved, **38 published on 31 existing condominium building
  pages** (umb-survey-ratings 10, modern-postmodern-styles 8, soma-survey 5,
  showplace-square-survey 5, umb-survey 3, transit-center-district-survey 3,
  modernistic-styles 2, soma-district-records 1, market-octavia-survey-forms
  1) and 160 declined — 139 because the building has no page, 15 unreinforced
  masonry rows on a parcel the roll dates after the 1990 survey, and 6 that
  repeat the page or describe a building that is gone. 18 stay unresolved
  because their page is one parcel of a multi-parcel map lot. **Still
  unresolved and not taken:** 66 that were never
  condominium-blocked; 31 where the resolver's answer may be the lot next
  door; 10 on parcels with no roll row. **Lots:** every target page was
  compared with the sf-parcels `mapblklot` of the finding's own parcel; 17
  seeded lot lists were corrected with `seed_pages.py condo --lots`.


- **Verified:** 2026-11-30 (`south-end-proposal-1989`: Paul A. Lord Jr.'s
  *A Proposal for a South End Historic District* for the Landmarks
  Preservation Advisory Board, March 1989, SFPL copy on the Internet Archive,
  `proposalforsouth1989lord`. Its building-specific section is a form per
  lot: name, original use, owner and tenant, date built, architect or
  builder, alterations. 75 forms, 56 contributory with a date; 46 published
  on 46 pages, 6 held, 2 unplaced (512 First, 156-164 Townsend), 2 declined
  as repeating the page. Ratings and National Register status not used.
  Learned: in the ARCHITECT/BUILDER line the OCR turns the "X" mark into
  "JL"; a mark before BUILDER means architect, after it builder. Names need
  OCR repair against known firms (Heiman for "Helman", Hornlein, Tilden,
  Righetti). Parser and facts in `/mnt/project-files/south-end-1989/`.)

- **Verified:** 2026-11-30 (`central-waterfront-survey-2001`: the SFPL copy
  of the Central Waterfront Cultural Resources Survey on the Internet Archive,
  `centralwaterfron00sanf`, is the one with the building forms the Planning
  PDF lacks (see "The Central Waterfront statement" above): 79 DPR 523
  forms, split on the "Page 1 of N Resource name" header. 50 facts from 47
  forms; 40 published on 31 pages, 20 of them seeded (a form is a full
  building history, so it earns a page where the building still stands);
  9 held (the building replaced since 2001, or the address gone), 1 unplaced (3240 Third: EAS and the form's
  block 9900 lot 84 disagree). **Remaining:** the 30 Pier 68/70 Bethlehem
  Steel forms (16-45) and forms 0-2 (Twigg boatworks, Pier 66, Bluepeter),
  all on Port land with no page; take them up if Pier 70 (4046001) gets a
  page. Learned: a form's header block/lot can belong to a neighbouring form,
  so place by the narrative address and use the block/lot only where the
  address is gone; owner blocks were stripped at the split. Scripts in
  `/mnt/project-files/central-waterfront-2001/`.)
