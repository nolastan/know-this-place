# sf-environmental-review — SF Planning environmental review documents (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id `sf-environmental-review`.
>
> - **Kind:** PDF reports · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — see the register for what that rates.
> - **Coverage:** all 172 address-titled documents read, in 93 projects, plus the whole named
>   single-site group of the project-titled set — 36 projects of 1974–1982, 36 of 1979–2005 — the
>   58 projects whose titles carry a street address later than first position, and the 38 documents
>   of the institutional-campus group; 916 findings, 637 resolved, 571 published.
>   All ~617 project-titled documents are grouped and sampled in the triage note below.
> - **Local corpus:** `research/corpora/sf-environmental-review/`
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** Draft and final environmental impact reports, initial studies and
  negative declarations published by the **San Francisco Department of City
  Planning / Planning Department** between **1975 and 2011**, digitized by the
  San Francisco Public Library. 789 of them are in the Internet Archive
  collection `sanfranciscopubliclibrary`; **172 are titled by street address**
  ("101 California Street : [draft] environmental impact report") and the rest
  by project or area name.

  **What this source gives that nothing else in the register does.** An EIR
  describes a site *as it stood before the project*, in the detail a
  preservation review demands — so it is the record of buildings that are no
  longer there, written while they still were. And it **states the assessor's
  block and lot outright**, which every other source has to be joined to EAS to
  get. 15 of the 16 documents in the first batch print the block; 11 print the
  lot as well, and two documents in the downtown batch print block *and* lot
  for every building in a table, their own site included.

  The address-level facts sit in three places, and they are the same three in
  every document: **"Project Site"** and **"Environmental Setting"** (what is
  standing, when it was built, of what, by whom, how big); **"Historic
  Architectural Resources"** (survey ratings, landmark and National Register
  status, the construction and alteration chronology, and often a page of the
  building's own history); and, in the older reports, a **"History of the Site"**
  section that goes back to the nineteenth century.

- **Where:** Cite the Internet Archive item page —
  `https://archive.org/details/<identifier>` — and name the report, its case
  number where it has one, and its year. The item page is what a reader can use;
  it carries the PDF, the page images and the text layer together.

- **How to get at it:**

  ```
  # the catalogue
  https://archive.org/services/search/v1/scrape
      ?q=collection:sanfranciscopubliclibrary AND (title:"environmental impact report"
         OR title:"initial study" OR title:"negative declaration")
      &fields=identifier,title,year,publisher&count=1000
  # the text layer for one item
  https://archive.org/download/<identifier>/<identifier>_djvu.txt
  ```

  Every item sampled is open: no `access-restricted-item`, no `licenseurl`, and
  a `_djvu.txt` on all of them. This is municipal work product, not a
  lending-library book, and that is the difference between this row and the
  *Here Today* row in the leads table. Fetch one item at a time with a
  three-second delay and a wall-clock deadline; `research/corpora/…/state.json`
  records what has come down, so a rerun resumes.

  **The batch unit is one project, not one document.** Almost every project has
  a draft and a final EIR and often an initial study as well, and the final is
  mostly comments and responses that restate the draft. **Read the draft.**

- **What is actually usable:** Sentences that pin a building to a year. The
  yield from sixteen documents was 61, and the shape is consistent:

  > "The existing wood and metal warehouse building was constructed in 1911 and
  > initially housed the Dyer Brothers Iron Works, which remained until 1935."
  > — 350 Rhode Island Street DEIR (1999)

  Two things that look promising and are not. The **project description** is a
  proposal: an EIR says what was intended, and whether it was built, and in what
  form, is a separate check against the assessor — nothing about the project
  itself belongs on a page. And the **cumulative-impacts and setting sections
  name dozens of nearby buildings**, but almost always by corner or by project
  name rather than by number.

- **Cautions:**
  - **Downtown is most of the collection.** The 1970s–80s office-tower boom is
    what generated the reports, so the address-titled set is heavily Financial
    District, South of Market and Rincon Hill. The first batch was deliberately
    picked to be everything *but* that, which is why it is spread over fourteen
    neighbourhoods; the unread ones are not.
  - **A converted industrial complex is a condominium now, and the directory
    contract refuses it.** The two richest documents in the first batch — 900
    Minnesota Street (the Schilling Wine Cellars) and 55 Laguna Street (the San
    Francisco State Teachers College campus) — are exactly the sites whose
    reuse turned them into condominiums, and **15 of the batch's 32 unresolved
    findings are that one cause.** Expect it: the buildings an EIR documents
    most fully are the ones a project was about to convert.
  - **The report contradicts itself, and the summary is the least reliable
    part.** 420-430 29th Avenue dates the parish hall 1925 "according to
    building permits" in the historic-resources chapter and 1926 twice in the
    project description; 55 Laguna dates Woods Hall 1926 twice and 1927 once;
    900 Minnesota gives the wood-frame additions as 1912–1941 and 1912–1949 and
    the winery's tenancy as ending in 1960 and in 1971. **Take the chapter that
    cites the permit or the survey, and record the disagreement in `conflict`.**
  - **The block and lot the report prints is the block and lot of its own
    day.** `resolve_eas.py` compares it against the parcel it resolves and
    prints the difference: of the 24 stated in the first batch, 5 matched
    exactly, 3 had been re-lotted since, and 1 crossed a block — 3575 Geary
    Boulevard, whose report names *two* parcels (Block 1083 Lot 2 and Block
    1084 Lot 4) and whose address resolves onto the second. **The printed
    parcel is evidence, not an answer**; it is at its most useful when it
    disagrees, because that is a lot line that has moved.
  - **The title address is the project's name, not necessarily an address on
    its own site — and resolving on it silently lands on someone else's
    building.** The 1981 report titled *2222 23rd Street* states its site as
    Assessor's Block 4216, Lot 1, the whole block bounded by Kansas, Rhode
    Island, 23rd and 24th. EAS's 2222 23RD ST is parcel 4158034 on a different
    block — a 1906 building across the street — while block 4216 today is many
    lots all addressed **2225** 23rd Street, the condominiums built on the site
    the report was about. `resolve_eas.py` resolved it, and only the printed
    block caught it. Two rules follow: **put the record's stated block on every
    finding from that record, not just the first**, or the resolver's
    printed-parcel comparison skips them silently and the check never runs; and
    where the title address and the stated block disagree, the finding is
    unresolved.

  - **The downtown reports are a rating index, not a building history.** The
    first batch was neighbourhood reports, where the yield is construction dates
    and architects. The 1975-1982 downtown reports are different in kind: their
    historic-resources chapters exist to say which buildings a tower would harm,
    so what they carry is **survey ratings for every building on and around the
    block, by street number, often with the assessor's block and lot beside it**.
    The 333 Bush initial study prints an eighteen-row table of block, lot,
    address, 1976 city inventory code and 1979 Heritage grade; the 222 Kearny
    DEIR prints twenty-four rows of address, building name and both ratings. Two
    thirds of this batch's findings came out of tables like those, and the
    building **name** attached to each number is the part no other source in the
    register supplies.
  - **A table is worth taking only if it survives its own OCR.** The same figure
    in the 101 Montgomery FEIR lists the same buildings, and its rating columns
    are dumped into the text layer detached from their rows — twenty ratings in a
    heap after the names. The tell is a spot check against a document that got
    the table right: three of its apparent alignments were wrong. **Read the
    names and the numbers off a scrambled table; do not read the values.** Where
    the only thing a row survives with is a marker meaning "of architectural
    importance", it is not worth a page.
  - **A demolition in a draft EIR is a proposal, not an event.** Every one of
    these reports describes buildings it is about to remove, in the future tense.
    A demolition finding needs a record that states it in the past tense — the
    101 California building "was demolished in 1974 after a destructive fire",
    the 201 Spear structure on lot 16 "was demolished in 1979", the 101 Mission
    brick building "has been demolished" in a *neighbouring* project's 1981
    report. Everything else is a **site-history** finding dated to the year the
    report saw the building standing.
  - **Check the parcel's build year against the fact's date before writing the
    description.** Two thirds of this batch resolved onto parcels the assessor
    dates *after* the fact — a 1907 building's page is a 1987 tower's page. A
    fact written flat ("the Robins Building was built to the design of T.
    Paterson Ross") then reads as a description of the building standing there
    now. Every one of them needs the frame: *stood here until*, *then on the
    corner*, *a building then standing here*. The check is one comparison per
    finding and it caught eleven in this batch.
  - **Resolve past the pre-1910 renumbering guard with the block and lot, not
    the number.** Four findings dated 1851-1907 were refused by the guard and
    resolved by hand on what the record itself supplies: the stated assessor
    block and lot (505 Sansome, 201 Spear), the stated corner (201 Spear again),
    or the roll agreeing with the record's own construction year (216 Pine, where
    the assessor also says 1907). The guard is right to refuse them; the record
    is what overrides it.
  - **`resolve_eas.py` refuses a number EAS puts on parcel 1300001.** That parcel
    is not a city block — it carries 101 through 106 Montgomery together — and
    its presence makes a clean single-parcel address look like an ambiguous one.
    Where the record names a block, the candidate on that block is the answer:
    105 Montgomery is 0288006 on block 288, and the California Pacific Building
    survives there as its own parcel.

  - **The block and lot a report prints belong to its own site, and attaching
    them to a vicinity finding turns the resolver's parcel check into noise.**
    Every one of these documents states the project's assessor block, and the
    same document then rates twenty buildings around the block that are on
    other blocks entirely. Carrying the project's block onto those findings made
    `report` print two "another block" lines and three re-lottings that were
    nothing of the kind, and would have buried a real OCR error if there had
    been one. Put the printed parcel on a finding only where the record prints
    it *for that building* — which downtown means the project site, the rare
    rating table that prints block and lot per row, and nothing else.

  - **Several parcels can be one building, and the assessor says so by filing
    them all at one address.** The 505 Montgomery tower stands on seven lots of
    block 227 and the 100 First tower on six lots of block 3721; every one of
    those parcels is active, carries its demolished predecessor's street number
    in EAS, and comes off the roll with **no build year and no storeys**, filed
    at 505 Montgomery Street and 100 First Street respectively. Resolving each
    finding onto its own parcel and seeding from the manifest would have made
    eleven pages for two towers. The tell is the roll's `property_location`
    against the parcel's own number, and the two lots on block 227 that do
    *not* match it — 0227011 (640 Sacramento, built 1907) and 0227027 (653
    Commercial, built 1923) — are exactly the two buildings the project kept.

  - **A scrambled site table is readable when the document restates it in
    prose, and these documents always do.** The 100 First Street and 505
    Montgomery Street reports both print their site buildings and their
    construction dates as two detached heaps in the text layer, and both walk
    the same list again, building by building with the year in parentheses, in
    the impacts chapter. Read the prose and use the table only to confirm the
    count. Where the roll can be checked afterwards it has agreed every time:
    the 521 Mission garage's 1952, 640 Sacramento's 1907 and 653 Commercial's
    1923 are all the roll's years too.

  - **The pre-1910 guard fires on a third of a downtown batch and is wrong
    about all of it.** These are 1980s surveys of buildings then standing, so
    the address is the surveyor's, not a number carried over from before 1909,
    and the renumbering question does not arise. Ten findings were refused this
    way and nine were resolved by hand on the roll year, the record's own block
    and lot, or both; the tenth was a genuine duplicate. Say so in the method
    rather than leaving them unresolved.

  - **The nineteenth-century material is pre-renumbering.** 2222 23rd Street's
    "History of the Site" quotes an 1884 gazetteer placing the San Francisco
    Pioneer Varnish Works on "Sonoma Street, between Twenty-third and
    Twenty-fourth" — a street name the report footnotes and the text layer does
    not carry. Nothing dated before 1910 in this source resolves without the
    renumbering checks in [loc-newspapers.md](loc-newspapers.md).
  - **OCR of a typewritten 1980s report is poor.** Numerals break ("1 964",
    "191 1", "Landmark No. 1 90"), and one alternatives chapter in the 299
    Dolores Street DEIR is scrambled beyond reading. Search for the fact in more
    than one place in the document; these reports repeat themselves constantly,
    and that redundancy is what makes them readable at all.

  - **A commercial condominium refuses as hard as a residential one, and it took
    the best document in the register with it.** The Emporium site EIR dates
    thirteen buildings on and around Jessie Street — the 1896 Parrott Building by
    Albert Pissis and its 1908 rebuilding behind the surviving Market Street
    facade, the 1916 annex, the 1933 Marking Building, the 1910 Red Cross
    Building, the 1913 Del Mar Hotel by MacDonald and MacDonald, the 1911
    Milwaukee Furniture Building, the 1907 American Type Foundry Building — with
    an architect or a builder for most of them. **Not one of them reached a
    page.** EAS files 835 and 845 Market Street under parcel 3705049, which has
    no roll row at all; the block is now 3705050, 3705051, 3705052, 3705055 and
    3705056, separate retail, office, cinema and department-store parcels of one
    address. The Jessie and Mission Street numbers no longer exist in EAS, and
    the parcel they would resolve onto is the same condominium. Expect this on
    any downtown block a shopping centre took.

  - **A multi-block project site states four assessor blocks and never says which
    building is on which.** The First and Howard Streets project describes
    nineteen buildings across blocks 3720, 3736, 3737 and 3721, and names three
    of them with dates and architects — the 1917 N. H. Cook Belting Company
    building by Ward and Blohme at 401 Howard, the 1925 Philadelphia Storage
    Battery Company building by Ashley and Evers at 218 Fremont, and 231 First,
    rebuilt after 1906 as the Thomson Machine Works on the site of the Selby Shot
    Works. All three numbers are gone from EAS, and the "put the record's stated
    block on every finding" rule cannot help, because the record states four.
    **A project site of more than one block cannot resolve its demolished
    buildings unless the report assigns each one to an area**; leave them
    unresolved rather than guessing the corner.

  - **A survey report bound into a housing project's appendix is a rating index
    for a whole neighbourhood.** The North Beach Hope VI EIR's appendix
    summarises a Historic Architecture Survey Report that evaluated **105
    properties** on DPR 523 forms across Francisco, Mason, Taylor, Water,
    Vandewater and Powell Streets, naming six of them for their builders — the
    Domenico Garibaldi and Antone Trapani and Mario Canepa flats, A. Larocca and
    Sons' wholesale seafood, the Robert Boardman Howard and Adeline Kent studios
    — and listing twenty-five more as contributors to a potential historic
    district. That one appendix produced 24 of this batch's published facts and
    18 of its 25 new pages, from a document titled after a public-housing
    project. **A HOPE VI or redevelopment EIR is a neighbourhood survey wearing a
    project's name.**

  - **The catalogue's year is the document's, not the project's, and a
    project-named document can be a sibling of one already read under a street
    number.** The 1991 initial study titled *Episcopal Homes Foundation San
    Francisco Towers* and the 1992 draft EIR titled *1661 Pine Street residential
    life care facility* are the same project on the same block; the earlier batch
    read the second under the leading-digit filter. Matching titles against
    `state.json` does not catch it, because the two share no words. **Match the
    project's block, not its title.**

  - **Triage of the 617 project-titled documents.** The catalogue query above
    returns 789 items. 172 have a street number at the front of the title and are
    read; the other 617 fall into eight groups, and the group predicts the yield
    far better than the size does. Sampled 2026-09-05.

    | group | docs | carries street numbers? | sampled evidence |
    |---|---|---|---|
    | **Named single-site projects** — one tower, hotel, store or apartment block, titled after the developer's project rather than its address ("One Sansome", "Daon Building", "Russ Tower", "Neiman-Marcus department store") | **162** in 93 projects | **Yes, densely.** The same document as the address-titled downtown reports. | The Russ Tower DEIR dates and credits 350, 334–340 and 344–346 Bush Street; the One Sansome DEIR dates the Holbrook Building at 58 Sutter Street to 1912 and names MacDonald and Applegarth. **Batch `named-sites-1974-1982` read 36 of these.** |
    | **Titles carrying a street address, but not in first position** — "Case No. 2003.0273E : 46 Geary Street", "Draft EIR : 1634-1690 Pine Street", "Francisco Place : office/condominiums, 530 Chestnut Street" | **50** by title shape, **58 projects** once the match is widened past `Street` to every street type | **Yes.** Single-site documents the leading-digit filter missed; the 1998–2013 ones append a consultant's historic resource evaluation. | The titles name the buildings outright. **Batch `address-in-title` read all 58.** |
    | **Institutional campuses** — hospitals, museums, libraries, schools, churches | **77** | **Yes, but few buildings each.** A campus document describes two or three buildings and restates them hundreds of times. | The 1992 Main Library FEIR carries 387 numbered-address mentions and nearly all are 100 Larkin Street and 45 Hyde Street; the 1998 Asian Art Museum DSEIR is the same two buildings, and records that 45 Hyde Street was demolished in November 1997. |
    | **Area and policy plans** — Mission Bay, Yerba Buena Center, the Downtown Plan, Rincon Hill, South of Market, Eastern Neighborhoods, the Housing Element, planning code amendments | **130** | **Mostly no.** They describe by street, block face and project name. | The 1,068 KB Downtown Plan DEIR yields **18** numbered-address mentions and the only building among them is 522/528 Howard Street, the plan's own case-study site; the rest are the department's own office address and figure captions. The South of Market plan tabulates development sites by cross street ("First & Harrison"). The exception is a redevelopment plan naming a surviving building outright: Rincon Point–South Beach names the Oriental Warehouse at 650–622 First Street. |
    | **Procedural notices** — notices of preparation, notices that an EIR is required, notices of availability | **96** | **Redundant.** A notice restates its own project's address and nothing else, and the project usually has a full document in the collection. | The 2008 CityPlace NOP names 935–939, 941–945 and 947–965 Market Street; the 2009 CityPlace DEIR names the same buildings *and dates them*. Read the DEIR. |
    | **Transportation corridors** — Third Street light rail, Caltrain downtown extension, Van Ness BRT, the bicycle plan, the Embarcadero Freeway | **30** | **No.** Stations and cross streets. | The Third Street LRT DEIS/DEIR's 286 apparent mentions are table-of-contents artefacts and agency addresses. |
    | **Airport** — SFO master plan and expansion, BART–SFO extension | **37** | **No, and outside the city.** | The 1992 SFO master plan FEIR: 34 mentions in 1.4 MB, none of them a San Francisco building. |
    | **Outside San Francisco** — Calaveras Dam, Lower Crystal Springs, Hetch Hetchy, San Andreas Pipeline, the Larkspur and Sausalito ferry terminals, Novato, Oakland Harbor | **35** | **No.** Not San Francisco addresses at all. | The Calaveras Dam DEIR: 19 mentions in 1.7 MB, all in Alameda and Santa Clara counties. |

    **Size predicts nothing here.** The two largest documents in the collection are
    Mission Bay and the Downtown Plan, and both are area plans that name almost no
    street numbers, while the 500 KB Russ Tower DEIR dates five buildings and
    credits four architects.

  - **A filter on the shape of a title is a filter on the source, and this one
    silently dropped a third of it.** The address-titled set was defined as "the
    title begins with a digit", and four batches carried that definition as though
    it were a property of the documents. It is not: **162** documents describe
    exactly one site in exactly the same way and are titled after the developer's
    project (*Russ Tower*, *Pan Magna Plaza*, *Welsh Commons*), and **50** more
    print the address in the middle of the title (*Case No. 2003.0273E : 46 Geary
    Street*). **Before treating a catalogue filter as a description of a source,
    check what falls outside it** — the check here was one regular expression over
    617 titles, and it found the best unread material in the collection.

  - **The pre-1978 reports predate the historic-resources chapter.** CEQA's
    architectural-resources requirement had not yet produced the chapter this
    source is mined for, and a 1974–1977 report answers the question in one
    sentence: nothing on the site is in *Here Today* or on the Board of
    Supervisors' landmark list. Nine of the ten empty documents in the 1974–1982
    batch are from those four years. **Start a batch of this source at 1978**, and
    read the earlier ones only for an appendix — the 1975 Bank of Tokyo DEIR is
    the exception precisely because it binds in a Heritage-commissioned history of
    the Alaska Commercial Building as its Appendix B.

  - **A merged downtown parcel keeps one of its old street numbers, and the block
    the report prints is what finds it.** Thirteen of the 1974–1982 batch's
    findings came back "the address does not exist today" and every one resolved
    on the record's own printed block: block 3712's buildings are 101 Market
    Street, block 289's are 1 Sansome Street, block 227's Old Sub-Treasury is 555
    Montgomery Street, block 3749's are 303 Second Street, block 313's City of
    Paris is 150 Stockton Street, block 238's Alaska Commercial Building is 350
    California Street. The project description states the block in the first two
    pages; read it before the historic-resources chapter.

  - **The seeder knows which parcel already has a page, and it is not always the
    path the resolver formed.** 46 Kearny Street resolved to parcel 0311007, whose
    page `seed-list` reported as already documented at
    `/san-francisco/union-square/kearny-street/30/` — a different street number and
    a different neighborhood from the `/financial-district/kearny-street/88/` the
    resolver had formed from the roll's address. **Run `seed-list` before writing
    the facts** and take its "already documented at" lines as corrections to the
    findings' paths.

  - **A `--overlap` run cannot see the pages the same run is about to seed, and a
    seeded page arrives already carrying other sources' facts.** All four of the
    First Street buildings this batch dated — the Marwedel, Langley and Michaels,
    Neustadter Bros. and Brandenstein Buildings — came back from the seeder with
    the Transit Center District Survey's own *"Built as the Marwedel Building"*
    line already on the page, so the batch's construction dates were duplicates
    before they were written. `--overlap` had reported them clean, because the
    pages did not exist when it ran. **Run `--overlap` a second time after
    `seed-list`**, and read the new pages' `historical_record` before writing to
    them; the four entries were rewritten as the one thing the survey had not
    said — that the four buildings are the First and Mission Historic District,
    and that all four stood on one project site.

  - **A whole batch of a source can be lost to a filter on the wrong half of the
    title.** The catalogue group this dossier calls "titles carrying a street
    address, but not in first position" was counted at 50 by matching `<number>
    <name> Street`. Widening the street-type alternation to Avenue, Boulevard,
    Place, Way and the rest found **58 projects**, and the extra eight include
    2800 Sloat Boulevard, 1315-1327 Seventh Avenue, 1645 Pacific Avenue, 965
    Geneva Avenue and 3711 Nineteenth Avenue — the only non-downtown material in
    the group. Count a group twice before believing its size.

  - **Fifteen of this group's projects were already read under a leading-digit
    title, and the catalogue says so.** 201 Folsom, 300 Spear, 300 Howard, 301
    Mission, 350 Mission, 375 Fremont, 55 Ninth, 524 Howard, 562 Mission, 50 Oak,
    901 Market, 1234 Howard, 1299 Sansome, 255 Seventh and 3575 Geary each have a
    sibling document whose title begins with the same number. **Match every
    project's address against the whole catalogue before fetching**, not just
    against `state.json`: the sibling is often a different document id for the
    same project, and the earlier batch read the draft while this group holds the
    notice. The one project that survives the check is 222 Second Street, whose
    1986–88 documents and whose 2010 office project are two projects on one site
    twenty-two years apart.

  - **The condominium refusal is now the single largest cause of unresolved
    findings in this source, and it correlates with the document being worth
    reading.** Eighteen of this batch's 35 refusals are condominiums: 1601 Larkin
    (the First Methodist Church site), 425 First (the Union Oil Company
    Building), 200 Dolores (the Ebenezer parsonage), 530 and 520 Chestnut (the
    Bauer & Schweitzer malt house), 900 North Point (Ghirardelli Square), 706
    Mission (the Aronson Building), 845 Montgomery, 1299 Bush, 2558 Mission,
    1645 Pacific, 450 Frederick, 75 Howard, 1490 Ocean, 2898 Sloat and 1020
    Vallejo. The pattern from the first batch holds citywide: **a project that
    generated an environmental review is usually a project that turned the site
    into condominiums**, so the buildings this source documents best are the ones
    the directory contract cannot give a page.

  - **Five demolished buildings can leave no page at all when the tower that
    replaced them is a condominium.** Block 647's 1634, 1650, 1656, 1660 and 1670
    Pine Street — a row of 1912–1917 Auto Row buildings, three by Heiman and
    Schwartz — merged into master parcel 0647007, which is retired, and the only
    active non-residential parcels on the site are two ground-floor retail units
    of the 2016 building at 1682 and 1690 Pine Street. **A retail unit is not the
    site of the building it replaced**, so the merged-parcel rule does not reach
    here and the five stay unresolved. The corner losses the same report records
    at 1690 Pine Street and 1501 Van Ness Avenue do resolve, because those are the
    same corners under the same numbers.

  - **The Russian Hill crest is filed under `nob-hill` by the assessor and under
    both directories by the site.** Parcels on block 150 and block 127 — 1000 and
    1020 Broadway, 1013-1017, 1023, 1034 and 1036 Vallejo Street, 1629 and 1637
    Taylor Street — carry `assessor_neighborhood: Russian Hill` and
    `analysis_neighborhood: Nob Hill`, and the site already has 1000 Vallejo in
    `nob-hill` and 1001 Vallejo in `russian-hill`. `--area-from-nhood` follows the
    analysis neighborhood, which puts this batch's eight crest pages with 1000
    Vallejo and with 1037 and 1045 Broadway. The split predates this run; see
    issue #201.

  - **An institutional campus resolves on its block and lot or not at all.** These
    documents name buildings, not numbers — Moffitt Hospital, Clarendon Hall, the
    Cathedral House, Simson African Hall — and the street number the resolver needs
    appears nowhere in them. What decides the batch is whether the report prints an
    assessor block and lot *and* that block is a single parcel. Where it is, the whole
    institution's chronology lands on one page: Laguna Honda (2842/7, eleven items from
    the 1867 Alms House to the 1957 shop), Grace Cathedral's close (246/1, eight),
    the Zoo (1 Zoo Road, nine) and **Golden Gate Park, which is Block 1700 Lot 1** —
    one parcel carrying the de Young at 75 Hagiwara Tea Garden Drive, the Academy of
    Sciences at 55 Music Concourse Drive and the Music Concourse itself, and whose page
    on this site is 6101–6701 Fulton Street. Where the block is many lots — UCSF's
    Parnassus Heights, the University of San Francisco's block 1144 — nothing resolves,
    and eleven well-documented buildings stayed unresolved for want of a number.
  - **EAS does not hold the street the report names, and the block and lot rescue it.**
    The Academy's own project address is 55 Academy Drive and the de Young's is 75 South
    Tea Garden Drive; neither street exists in EAS, and `resolve_eas.py` refuses the
    whole group with "no EAS street". EAS holds 55 MUSIC CONCOURSE DR and 75 HAGIWARA
    TEA GARDEN DR instead, both on parcel 1700001 — which is the parcel the reports
    print on their own covers. **Check the printed block against `sf-parcels` before
    writing a campus batch off**; twenty findings turned on it here.
  - **The distribution list is forty street numbers and none of them is a fact.** Every
    report ends with the agencies, libraries, newspapers and neighbours it was mailed to,
    at their own addresses — the Foundation for San Francisco's Architectural Heritage at
    2007 Franklin Street is in nearly every document in this source — and the neighbours
    are private individuals at home, whom the privacy limits bar outright. An extractor
    keyed on "number + street name" finds the mailing list and little else in a campus
    document. Key it on a construction verb near a year and look the address up
    afterwards.
  - **A parcel with two street frontages seeds under the wrong one.** Parcel 0766002,
    the Civic Center courthouse block, is 400 McAllister Street to the assessor and 401
    Polk Street to EAS. `manifest` took the street from the finding, and `seed-list`
    built a page titled "400–401 Polk Street" at `/tenderloin/mcallister-street/400/`
    — a page that contradicts its own breadcrumb, and `validate.py` passes it. Compare
    each manifest row's street against the roll's `property_location` before seeding.
  - **This source disagrees with the context statements about construction dates, and
    the disagreement is the finding.** Five of this batch's facts were already on their
    pages from a survey with a different year: the Cadillac Hotel (1907 in the
    architects' biographies, 1909 here), the Kaiser Foundation Hospital (1953 / 1954),
    the Cathedral School for Boys (1965 / 1966), the old Main Library (1916 / 1917) and
    the California State Building, where this source disagrees with *itself* — 1922 in
    the State's own report, 1923 in its cultural resources chapter, 1926 in the Main
    Library and Courts Building reports. Each was declined as a duplicate and the
    disagreement written into the page's `unknowns` instead. **Two sources with two
    years is not a duplicate to drop silently.**
  - **The campus parcel's roll year is one building of many, so `--overlap`'s
    replacement-building warning fires on facts that are not about a replaced
    building at all.** Twenty-three of this batch's findings predate the roll year of a
    parcel that carries a whole campus. The frame those need is not "stood here until"
    but the building's own name — "Clarendon Hall was built on the Laguna Honda campus" —
    and the warning stays lit afterwards. Read each one; do not rewrite them all into
    demolitions.

- **People:** These reports name project sponsors, property owners and the
  neighbours who wrote comment letters, and all of that is barred by "Privacy —
  hard limits" in the root [AGENTS.md](../../AGENTS.md). Take the **architect,
  the builder, the firm that occupied the building and the artist credited with
  a work in it** — Willis Polk and Company at 299 Dolores, the Fisk Rubber
  Company at 1611 Pine, Reuben Kadish's 1936 mural at 55 Laguna. Leave the rest.
  Two shapes to watch: a building **named after its owner** in the report's own
  shorthand ("the McNear building" at 22-30 Alta Street) can be used as the
  building's name but not as a biography — the first batch takes the name and
  drops the owner's office and company; and a **designated landmark's official
  name** carries a person's name by definition (City Landmark No. 190, the
  Charles L. Hinkel House), which is a published designation, not a fact about
  a resident.

- **What this source is for, in one case.** The page for 20-30 Alta Street
  carried a 1937 building by Angus McSweeney, from the Modern Architecture and
  Landscape Design context statement, with no hint that it is gone. This
  source's 1998 report for the site says the building went up in 1935, was
  remodelled in 1937 and was **demolished by the City in 1992** after storm and
  roadwork damage — and the 2025 assessor's roll still classes the parcel
  "Vacant Lot Residential w/ Restriction". A context statement records what a
  survey found; an EIR records what a project was about to remove. **Where the
  two disagree about whether a building still stands, this is the source that
  knows.**

- **Citation label:** the publisher, the report's own title, its case number
  where it has one, and the year:

  > San Francisco Planning Department, *900 Minnesota Street: Draft
  > Environmental Impact Report*, Case No. 2004.0027E, 2005.

  On a page, name the report and the year and link the Internet Archive item.

  - **The consultant's report bound into the back of an environmental review is
    where the dates are.** From about 2000 the Planning Department stopped
    describing buildings itself and started appending the historian's own work: a
    Page & Turnbull historic resource evaluation, a McGrew Architecture report, a
    Carey & Co. Section 106 review. Those appendices are the densest part of the
    document by a wide margin — Carey & Co.'s twenty-nine-property survey in the
    275 10th Street EIR gives a construction year, an architect or builder and an
    occupancy history for each, taken from the building permits on microfilm, and
    the EIR's own chapters repeat perhaps a fifth of it. **Read to the end of the
    appendices**; the summary chapters are a table of contents for them.
  - **The appended report and the chapter that summarises it disagree, and the
    appendix is the one that did the research.** The 275 10th Street EIR's own
    setting chapter says the building was commissioned by John Cassaretto for the
    G & H Price Pump and Engine Company; the Section 106 review it appends names
    the architect E. A. Neumarkel and the owner as G. W. Price, from the original
    permit. Its initial study then swaps two of the three site buildings' dates.
    This is the "the summary is the least reliable part" caution above, one layer
    further in: **the chapter that cites the permit or the survey wins, and from
    2000 on that chapter is usually in the appendices.**
  - **A project site that is a surface parking lot yields nothing, and the report
    says so on its first page.** Six of the thirty-seven projects in the
    1995–2011 batch — 631 Folsom, 888 Howard, 55 Ninth, 201 Folsom, 300 Spear and
    both 450 Rhode Island projects — sit on cleared ground, and their initial
    studies never come back to buildings. The tell is in the project description:
    "currently occupied by a surface parking lot".
  - **Two projects prepared together share one report's text.** 201 Folsom Street
    and 300 Spear Street were the two halves of one requested rezoning, and their
    2002 draft EIRs repeat each other's setting chapters almost word for word.
    Read one, note the other as read, and record the findings once.
  - **The buildings a report describes are mostly gone, and the assessor says
    which — but not all of them are.** Twenty-four of the fourth batch's findings
    landed on a parcel the roll dates after the fact, and the split is even: some
    are demolitions (248 Front, 560 Mission, 350 Fremont, 275 10th, 340 Mission,
    250 10th, 227 7th) and some are rehabilitations of the very building described
    (21 Clarence Place, 1000 Van Ness, 50 Oak). The report itself distinguishes
    them — a project that *converts* a building says so in its project
    description — so read that before choosing between "stood here until" and an
    ordinary construction date with the roll year stated as a disagreement.
  - **A retired street number resolves through the project's own merged parcel,
    not through the street.** Half of the fourth batch's unresolved findings are
    numbers EAS no longer holds, and for a project's own site buildings the answer
    is usually one query away: the report names the lots, the lots merged, and the
    merged parcel keeps one of the old numbers. 246 and 250 Front Street are 248
    Front Street; 64 and 72 Dore Street are 275 10th Street; 70 Oak Street is 50
    Oak Street; 562–572 and 554–560 Mission Street are both 560 Mission Street.
    The vicinity buildings are the ones that genuinely die.
  - **The Klockars blacksmith shop is 443 Folsom Street, not 449.** Two reports in
    this source give City Landmark No. 149 at 449 Folsom Street, which EAS does
    not hold; the parcel next door at 443 Folsom Street is active, industrial and
    dated 1913 by the roll against the landmark's 1912.

- **Coverage:** all 172 address-titled documents read, in 93 distinct projects.
  The first sixteen were deliberately outside downtown — 61 findings, 29 resolved
  onto 13 pages; 1055 Stockton yielded nothing, its EIR saying neither building
  on the site was on any list of historical, architectural or cultural interest
  and giving no construction date for either. The second batch is **the earliest
  downtown reports, 1975–1982**: 21 documents, one per project, the draft where a
  project has a draft and a final — 120 findings, 78 resolved, 73 published on 52
  pages, 17 of them seeded by that run. Three of the 21 yielded nothing (750
  California Street, a vacant site whose neighbours are all named without street
  numbers; 71 Stevenson Street, a final initial study that defers historic
  buildings to the EIR; 135 Main Street, whose only usable fact is a demolition
  it records at 101 Mission Street). The third batch is **the downtown and South
  of Market projects of 1983–1991**: 19 documents, one per project — 110 findings,
  77 resolved, 59 published on 44 pages, 11 of them seeded by that run. Two of
  the 19 were near-empty: 600 Harrison Street is a surface parking lot whose
  initial study found historic resources insignificant, and 101 Second Street
  gives its three site buildings a Heritage rating and neither a name nor a date.
  Its richest documents are 505 Montgomery Street and 100 First Street, which
  between them date thirteen demolished buildings, and 343 Sansome Street, which
  gives the 1908 Howard and Galloway building and its 1929 Crown Zellerbach
  remodelling by Sam Hyman and Abe Appleton. The fourth batch is **the address-titled projects of
  1995–2011**: 37 documents, one per project — 147 findings, 96 resolved, 72
  published on 43 pages, 12 of them seeded by that run. It finishes the
  address-titled set. Six of its 37 projects yielded nothing, all surface parking
  lots or cleared sites: 631 Folsom Street, 888 Howard Street, 55 Ninth Street,
  201 Folsom Street, 300 Spear Street and both 450 Rhode Island Street projects.
  Its richest documents are the ones that append a consultant's report — 275 10th
  Street, whose Carey & Co. Section 106 review dates twenty-nine properties around
  the block of Tenth Street between Howard and Folsom; 178 Townsend Street, whose
  building history walks the California Electric Light Company's Station B from
  its 1888 commission to Percy & Hamilton through to the 1995 demolition of its
  150-foot smokestack; and 949 Market Street, which dates the Empress Theater to
  the day it opened. The fifth batch is the **named single-site projects of
  1974–1982**: 36 documents, one per project — 59 findings, 43 resolved, 39
  published on 20 pages, 2 of them seeded by that run. It is the first batch out of
  the project-titled set, and its richest documents are One Sansome (the Holbrook
  Building of 1912 by MacDonald and Applegarth), the Bank of Canton headquarters
  (the first U.S. Branch Mint of 1849 and the Sub-Treasury of 1875–77 on the same
  spot), Russ Tower (the Mining Exchange Building of 1923 by Miller & Pflueger and
  two demolished neighbours by T. Paterson Ross and S. Heiman), the Daon Building
  (280 Battery Street by Lewis P. Hobart, 1908, and two by B. G. McDougall),
  Neiman-Marcus (the City of Paris building of 1896 and its 1909 Bakewell and Brown
  interior) and the Bank of Tokyo (the Alaska Commercial Building of 1909 by Meyers
  and Ward). Ten of its 36 yielded nothing, nine of them from 1974–1977, before the
  historic-resources chapter existed.
  The sixth batch is the **projects whose titles carry a street address later than
  first position**: 58 projects, one document each — 109 findings, 74 resolved, 73
  published on 55 pages, 31 of them seeded by that run. Fifteen more projects in
  that catalogue group were dropped unread because an earlier batch had already
  read the same project under a leading-digit title, and two as pre-1978. Nine of
  the 58 yielded nothing: 1036 Mission Street, 1080 Sutter Street, 1415 Mission
  Street, 1840 Washington Street, the India Basin notice for 700 and 900 Innes
  Avenue, the 2200 block of Funston Avenue, 2700-2750 Jackson Street, 701 Lombard
  Street and 5600 Third Street. Its richest documents are 1634-1690 Pine Street
  (five Auto Row buildings of 1912–1917, three of them by Heiman and Schwartz for
  L. A. Meyers), the 50 First Street project (the Marwedel, Langley and Michaels,
  Neustadter Bros. and Brandenstein Buildings, 1907–1917, the whole of the First
  and Mission Historic District), CityPlace at 935-965 Market Street (the Pantages
  Theater, a Paff & Baur front of 1909 and John Galen Howard's 1901 Empress
  Theater, which Sid Grauman took in 1917 and renamed The Strand), One Rincon Hill
  (Lewis P. Hobart's Union Oil Company Building of 1940-41 with MacDonald & Kahn,
  and Ralph N. Kerr's 1953-55 clock tower), 1000 Broadway (the first house on
  Russian Hill, built 1853 by the contractor Charles Homer and demolished in 1910,
  and the Worcester, Polk, Farr and Morgan houses around it) and 46 Geary Street
  (two buildings of 1906-07 by Meyer and O'Brien and by Bliss and Faville, welded
  into one behind Ward Thomas's 1956 curtain wall).

  The seventh batch finishes the named single-site group: the **projects of
  1979-2005 titled by project name**, 36 documents, one per project — 141
  findings, 102 resolved, 98 published on 53 pages, 25 of them seeded by that run.
  Ten of the 36 yielded nothing: Underwater World at Pier 39, the 300 Ulloa Street
  residential care facility, the Bridgemont High School site subdivision, Natoma
  Mews, Pacific Center, the Pacific Exchange, the Post Street Medical Center, the
  Pan-Med medical office building, the Pier 70 heliport and Butterfly Discovery
  Park — vacant sites, park and pier projects, campus additions, or buildings the
  report itself found unrated. Its richest documents are the Emporium site
  expansion (thirteen dated buildings, none of which could be placed), the Geneva
  Office Building demolition project (City Landmark No. 180, documented from its
  groundbreaking on 15 July 1900 through the 1906 collapse of its north wall to
  its closure after Loma Prieta - eight published facts on one page), the North
  Beach Hope VI survey appendix, First and Howard, Brannan Square, the Neiman
  Marcus expansion and the Church Street Apartments study of the Daphne Funeral
  Home, whose commission Frank Lloyd Wright lost to A. Quincy Jones.


  The eighth batch is the **institutional-campus group**: hospitals, universities,
  museums, libraries, churches, the zoo and the civic buildings around them — 38
  documents in 35 projects, one document per project except the Main Library, whose
  final EIR was read with its draft. 169 findings, 139 resolved, 129 published on 37
  pages, 17 of them seeded by that run. The triage note called this group "yes, but few
  buildings each", and that is right about the documents and wrong about the yield: a
  campus document restates two or three buildings hundreds of times, but a campus is
  also a single parcel, so the whole institution's chronology lands on one page. Its
  richest documents are the Laguna Honda Hospital replacement EIR (the Alms House of
  1867, the 1907–08 concrete infirmary, Newton Tharp's Clarendon Hall of 1908 and John
  Reid, Jr.'s Main Hospital Building of 1926 with its wings of 1928, 1930 and 1935),
  the Grace Cathedral close alterations EIR (the Crocker mansion of 1876, the fence of
  about 1877 that survived 1906, Lewis Hobart's Cathedral House of 1912 and Diocesan
  House of 1935, and the cathedral itself begun in 1928 and finished in 1964), the
  California Academy of Sciences EIR of 2003 and the de Young EIR of 2000 — which
  between them date twelve buildings and name nine architects inside Golden Gate Park —
  the State of California's Civic Center complex EIR (Bliss & Faville's State Building
  of 1922, won in a competition held between August 1916 and February 1917, and the
  Yerba Buena Cemetery that was on the block until the mid-1860s), the Courts Building
  EIR (three buildings on the courthouse block, 1906 to 1932, with Norman R. Coulter's
  1912 truck showroom among them) and the UCSF long range development plan amendment,
  whose Carey & Company evaluation dates the Hellman Building of 1914, the Nathaniel
  Gray funeral home of 1918 and Erich Mendelsohn's Maimonides Hospital. Eight of the 38
  documents yielded nothing usable: St. Mary's Medical Office Building, the Masonic
  Temple addition, the Ralph K. Davies Medical Center development plan, the two 2007
  and 2009 notices of preparation, the USF mitigated negative declaration notice, and
  the Grace Cathedral expansion initial study.

  The ninth batch is the **area-and-policy-plan group**: 18 of the highest-yield
  documents out of the 56 project-documents (76 IA items) the group classifier
  produced — the Downtown Plan EIR, the two Rincon Hill plans, the I-280 Transfer
  Concept Program, Glen Park, Visitacion Valley, Bayview Hunters Point, Mission
  Bay, Mid-Market, Van Ness Avenue, South of Market and its supplement, South
  Bayshore, Golden Gate Park, three Yerba Buena Center supplements and the
  unreinforced-masonry-building seismic-safety EIR — read whole in their
  historic-resources chapters and inventory appendices. 288 findings, 156
  resolved, 134 published on 121 pages, 26 of them seeded by the run. Its richest
  documents are the Downtown Plan EIR's Appendix E — Table E.3, a ~900-row rated-
  buildings inventory reconstructed by coordinate from the DjVu word XML after
  line-based parsing failed, of which the name/address rows that survived the
  OCR cleanly were recorded and the detached rating columns refused — and Table
  E.4, the 37-building demolitions list of 1979 to October 1982; the I-280
  document's Appendix F warehouse inventory (Castle Brothers, the Oriental
  Warehouse, the Audiffred, the Ferry Building, Rincon Annex and a run of Howard
  Street survivors); the Rincon Hill 2004 building histories (Sailors' Union,
  Hills Brothers, the Coffin-Redington and Gimbel buildings); the Visitacion
  Valley Schlage Lock factory chapters, which date the plant's buildings and
  disagree with each other about two of them; and the Glen Park plan's
  California-Register evaluations. The lower-yield groups triaged in the note
  above — procedural notices, transportation and airport, out-of-city — were
  scanned for numbered-address mentions and produced nothing to publish.

  **Remaining: the finals and supplements of projects whose drafts are read
  (~209 catalogue items, mostly restatement) and the lower-yield area-plan
  documents scanned but not read whole.** The four tables this line used to
  name are done (`area-plan-tables.json`, 2026-09-27) — and one of them never
  existed: the Van Ness Avenue Plan DEIR counts 47 significant buildings but
  does not print the list, which is in the Heritage survey it cites.

- **Planning's own document list, 2017-2026.** sfplanning.org lists the
  department's current environmental review documents at
  `https://sfplanning.org/environmental-review-documents?items_per_page=50&page=N`
  (pages 0-9, 495 projects, almost all published 2017-2026, 2,360 linked
  documents). None of it is in the SFPL scans this dossier was built on.
  `/mnt/project-files/erd-2012/crawl.py` lists every row into `rows.jsonl`;
  `fetch.py OUTDIR` downloads the documents whose titles match
  `histor|HRE|cultural` (33; env `PAT` widens it) and runs `pdftotext`.
  Links are of two kinds: `external/link.ashx?Action=Download...` serves the
  PDF directly; `SharedLinks.aspx?accesskey=K` is an HTML shell, and the PDF is
  `https://citypln-m-extnl.sfgov.org/REST/sharedlinks/%7ba4a7dacd-b0dc-4322-bd29-f6f07103c6e0%7d/K/content`.
  Three access keys (Portsmouth Square, 469 Stevenson, 770 Woolsey) answer
  "link is either expired or invalid". The richest documents are the
  consultants' historic resource evaluations bound in as appendices, and the
  survey DPR forms: they print the APN, transcribe the original permit, and
  name the architect and builder. Use a construction year only when it rests
  on a permit, a newspaper or a dated map, not when the form takes it from the
  Property Information Map or the assessor.

- **Verified:** 2026-12-01 (Planning's 2017-2026 document list crawled; the
  Hub Plan Draft EIR's Appendix C read whole: ICF's 2018-2019 DPR forms for
  27 buildings, 22 facts published on 20 pages, batch
  `planning-site-2017-2026.json`. Then, the same day, the other 29
  historic-resource documents screened (`cands.py` for address-and-year
  sentences, then each subject property by hand): most subjects were already
  on their pages from Article 10, the NRHP nominations or the DPR forms.
  New: Kostura's 2017 evaluation of 425 and 439-445 Washington (S. H. Woodruff,
  1906-07; 1967 fronts), Fire Station 13's 1974 permit (Portman and Griffith)
  and its 1976 Marie-Rose sculpture, 1123 Sutter (August Nordin's 1926 mortuary
  for Halsted & Co., page seeded) and 1122 Sutter, Bethel AME's 1969
  fellowship hall, and Embarcadero Plaza's 1974 renaming: 12 facts on 7 pages.
  Not paged and worth a seed later: the Potrero Power Station (1201 Illinois,
  Station A 1901-02; warehouses at 401 and 435 23rd Street, 1923 and 1929) and
  the Stonestown Twin theatre (501 Buckingham Way, 7295/022, George K. Raad,
  1970). Then the initial studies, negative declarations and certificates
  of determination (282 fetched to `erd-2012-is/`, PDFs deleted after
  `pdftotext`; `is_cands.py` maps each title to its page): almost all of
  their dates are the assessor's, restated, and add nothing. Published: the
  Fillmore West at 10 South Van Ness, the Grubstake's lunch wagon at 1525
  Pine, 768 Harrison's occupants, the O'Day garage at 67 Belcher; and from
  the appendices, the Western Sugar Refinery warehouses (401-435 23rd
  Street, seeded) and the Stonestown Twin (on 495 Buckingham Way, parcel
  7295035, which the 2022 HRE gives for 501): 8 facts on 6 pages. The Power
  Station itself is not paged: its 2018 parcels (4175/006, /017) were retired
  in the 2022 re-parcelization. This list is done.)

- **Verified:** 2026-11-13 (retired-address pass over the 461 unresolved
  rows whose number EAS no longer holds or splits across parcels: 169
  resolved, 18 by the resolver and 151 by hand; 91 published on 51 pages, 7
  of them seeded, 53 as site history with page text reworded per row; 78
  declined, among them 19 bare survey ratings, 19 where city data does not
  show whether the building still stands, 11 undated, 10 about a predecessor
  with no page and 9 told twice. 292 stay unresolved and are listed with
  what the trace found in
  `research/findings/sf-environmental-review/retired-addresses-unresolved.md`;
  the resolved rows are in `retired-addresses-resolved.md` beside it.
  **What it learned:** these reports describe the site before the project,
  so most recovered rows are predecessors (LESSONS.md, "An environmental
  report describes what was on the site before the project").)
- **Verified:** 2026-11-10 (#556, the findings the old condominium rule held
  back, re-resolved now that a condominium is paged as a building; nothing
  new was read). 108 findings move from unresolved to resolved: **41 published
  on 23 pages, 10 of them seeded** as condominium buildings, and 67 declined.
  **This source describes a site before a project, so most of what a
  condominium blocked is about the building the condominium replaced.** On a
  page that already existed those went in as `site history`; where no page
  existed and the roll dates the building after the record, the finding is
  declined and no page is seeded (25 findings, 17 parcels). The other declines
  repeat what the page already says from the Planning Commission minutes or a
  National Register nomination, are undated, or are not about the building (a
  noise reading, a fuel tank closure). Eight more that would also resolve are
  left unresolved: five where the resolver's answer may be the lot next door
  (75 Howard, 700 Mission, 699 Second, 897 California, 201 Folsom), two at 153
  Kearny, whose page is a unit parcel and not yet a building page, and 1190
  Sacramento, which was never condominium-blocked. **Lots:** eight of the ten
  seeds matched their sf-parcels `mapblklot`; 400 Beale was missing two units
  the roll classes as apartments. 2101 Bryant shares map lot 4080067 with the
  2009 building at 2125 Bryant, so its page rightly lists only the 23 units
  the roll files at 2101 and dates 1919 — **one map lot is not always one
  building.**

- **Verified:** 2026-09-27, eleventh run: the four tables left unmined inside
  the area-plan documents, 320 findings in `area-plan-tables.json`, 257
  published. **Bayview Hunters Point DEIR (2004) Appendix B, Table B-1** —
  Carey & Company's reconnaissance survey matrix, six fold-out leaves
  (600–610), 252 rows: 251 numbered buildings with construction date (mostly
  circa), style, historic use, historic status and Carey rating, plus one
  unnumbered bridge. 226 resolved; 216 published as a second survey panel
  ("Bayview Hunters Point redevelopment survey (2004)": style, year built as
  surveyed, historic use, and the 1976 rating and *Here Today* page where the
  page lacked them) on 216 pages, **108 of them seeded by this run** (110 with the two below); 55 of
  those pages state in `unknowns` a roll year more than fifteen years after the
  survey's (never where the roll says 1900, which is a bucket). 1863 and 1867 Oakdale,
  which the matrix lists twice with different dates, carry that contradiction
  in `unknowns` instead of a panel. **Mission Bay
  DEIR (1988) Table VI.I.1** — 47 numbered addresses: 20 1976 ratings
  published as timeline entries on 19 pages, the rest declined as already on
  the page or as Heritage-list presence with no rating. **Golden Gate Park
  Master Plan DEIR (1997) Table 27 and the p. 189 contributing-structures
  list** — 22 findings on place pages, 17 published, among them construction
  years for eleven places that had no dated entry at all, and a correction:
  the Alvord Lake Bridge page called it a National Historic Landmark, and it is
  a National Historic *Civil Engineering* Landmark. **Van Ness Avenue Plan
  DEIR** — zero rows; see Remaining above. What it learned: **the OCR garbles
  every shaded row of the Bayview matrix** (the "changed since 2001"
  highlight), turning addresses into noise; the page images at
  `https://archive.org/download/<id>/page/n<leaf-1>_w2400.jpg` (append
  `_rot270` for a sideways table) were legible and were transcribed instead;
  **set `extra.record_date` on every row of a modern survey table** — without
  it the renumbering guard refused every circa-1880 house the 2004 matrix
  addresses in 2004's numbers; and **the matrix lists 1863 and 1867 Oakdale
  twice**, in two activity nodes with different dates and styles — stated,
  not adjudicated.
- **Verified:** 2026-09-21, tenth run: the unread draft-stage documents — all
  84 catalogue items never previously read (38 draft EIRs plus 46 initial
  studies, negative declarations and related reports; same-project volumes
  read as one work unit, so 72 reads) — 1,100 findings, 450 resolved, 353
  published on 257 pages, 84 of them seeded by the run. Its richest documents
  are the Federal Building DEIS (the San Buenaventura rated-buildings tables
  for both Market Street Areas of Potential Effect — Hotel Odeon, the Old Post
  Office, Odd Fellows Hall, the Bell/Embassy Theatre's actual 1995 demolition,
  plus the federal building inventory); the 1973 Yerba Buena Center clearance
  EIR (the on-foot Fourth/Folsom/Howard survey of what stood on the
  redevelopment blocks, and Table E-29's October 1971 census of 101
  residential hotels used as relocation housing); the Kaiser Geary Campus DEIR
  appendix (the whole 1954–1985 campus build-out and the former French
  Hospital's National Register trio); the Giants ballpark DEIR (the Berry
  Street warehouse roster and Steamboat Point shipyard history); and the
  Yerba Buena Island ramps DEIR (the naval station's DPR forms — Quarters
  1–10, Nimitz House, the 1934 fire and 1935 rebuild). What it learned:
  **subagents reading one document each scale the batch** — 72 parallel
  extraction passes digested ~7,000 candidate address mentions into the
  findings, and per-document JSON fragments merged cleanly into one file;
  **a printed assessor block belongs to the project site, not to every
  building its survey table lists** — the 600 California and California-Powell
  studies filed their neighbours' rows under the project's own block, which
  produced most of the run's 119 recorded-resolution conflicts, all resolved
  by address rather than by the printed lot; **two scans of the same draft EIR
  differ in what they record** — the January 1975 Bechtel draft records
  occupants and vacancies where the August draft records demolitions, so both
  scans earned their read; and **the C&R volumes of an EIR add little** — the
  America's Cup responses reprinted the draft's cultural-resources text with
  almost nothing new, and its appendix volume was scanned upside-down into
  unreversed OCR.

  **2026-09-19**, ninth run: the area-and-policy-plan group — 18 of 56
  project-documents (76 IA items) read whole — 288 findings, 156 resolved, 134
  published on 121 pages, 26 of them seeded. What it learned: **a fixed-column
  table is a two-dimensional object** — the Downtown Plan's Table E.3 came out
  only by clustering DjVu word coordinates into columns per page, because the
  text layer emits the table as heaps of names, numbers and ratings with no row
  structure at all; **a row that keeps only its name, address and block/lot is
  still a finding**, but the detached rating columns are not, so E.3 shipped as
  name-and-presence facts and not ratings; **the same building can carry two
  names the document does not reconcile**, so the Southern Police Station is
  "460 Fourth" in one supplement and the Salvation Army Building at "360 Fourth"
  in the next, and the conflict is recorded rather than adjudicated; **chapters
  of the same EIR disagree about their own plant dates**, which is what the
  Schlage Lock `unknowns` lines record; and **`address_range_as_recorded` is
  read as a range even when it holds a single number**, which cost a second
  resolution pass.

  **2026-09-06**, eighth run: the institutional-campus group — 38 documents in
  35 projects — 169 findings, 139 resolved, 129 published on 37 pages, 17 of them seeded.
  What it learned: **an institutional campus resolves on its block and lot or not at
  all**, because these documents name buildings and never their street numbers, and the
  block decides — Laguna Honda, Grace Cathedral's close, the Zoo and the whole of Golden
  Gate Park are each one parcel and each got one chronology, while UCSF's Parnassus
  Heights and the University of San Francisco's block are many lots and got nothing;
  **EAS does not hold the streets these reports name**, so 55 Academy Drive and 75 South
  Tea Garden Drive are dead ends and the printed block 1700/1 is what places twenty
  findings; **the distribution list at the back is forty street numbers and no facts**,
  and the neighbours on it are private individuals the privacy limits bar; **a parcel
  with two frontages seeds under the wrong street** unless the manifest row is checked
  against the roll's `property_location`; and **this source disagrees with the context
  statements, and with itself, about construction dates**, which put five conflicts into
  five pages' `unknowns` rather than five duplicate timeline rows on the pages.

  **2026-09-05**, seventh run: the rest of the named single-site group — 36
  projects of 1979-2005 titled by project name, one document each — 141 findings, 102
  resolved, 98 published on 53 pages, 25 of them seeded. What it learned: **a commercial
  condominium refuses as hard as a residential one**, and the parcel with no roll row is
  the master rather than a missing record, which is why the Emporium site's thirteen
  dated buildings reached no page at all; **a project site of more than one block cannot
  place its demolished buildings**, because the report states four assessor blocks and
  never says which building stood on which; **a HOPE VI or redevelopment EIR is a
  neighbourhood survey wearing a project's name**, and the North Beach Hope VI appendix's
  105-property evaluation gave this batch most of its pages; **the catalogue's year is the
  document's and not the project's**, so a project-named study can be the sibling of one
  an earlier batch read under a street number with no word in common; and **seeding a page
  rewrites its neighbours**, so `validate.py` fails on pages the run never opened until
  every page it names is rendered. It also learned the hard way, after review, that **an
  entry belongs to one date**: this source's passages walk a building through decades in a
  sentence, and the first pass shipped timeline items dated 1986 that ran on into 1998. The
  batch was split from 113 findings into 141 so that each page item is one dated event.

  **2026-09-05**, sixth run: the 58 projects whose titles carry a street
  address later than first position, one document each — 109 findings, 74
  resolved, 73 published on 55 pages. What it learned: **the group's size was
  wrong because the filter that measured it was**, and widening the street-type
  match past `Street` turned 50 documents into 58 projects and added all the
  non-downtown material in the group; **fifteen of its projects had already been
  read under a leading-digit title**, which only a match of every project's
  address against the whole catalogue catches; **`--overlap` cannot see the pages
  the same run is about to seed**, so a seeded page's existing facts have to be
  read again after `seed-list` (four First Street construction dates were
  duplicates of the Transit Center District Survey before they were written); and
  **the condominium refusal is now this source's largest single cause of
  unresolved findings**, 18 of 35 here, because a project that generated an
  environmental review is usually a project that turned the site into
  condominiums.

  **2026-09-04** (two runs on the same day. The first promoted the row
  from the leads table and mined the outside-downtown batch: 16 documents, 61
  findings, 29 resolved, 21 published on 13 pages. What it learned: **the
  assessor's block and lot come free from this source**, which no other
  registered source gives; **the batch unit is the project, not the document**,
  because draft and final restate each other; **condominium conversion is the
  dominant refusal**, and it hits precisely the best-documented sites; and **the
  reports contradict themselves between chapter and summary**, so the chapter
  citing the permit or the survey is the one to take.

  The second run read the earliest downtown reports, 1975–1982: 21 documents,
  120 findings, 78 resolved, 73 published on 52 pages. What it learned: downtown
  reports are **rating indexes** rather than building histories, and their tables
  of address, name and survey grade are the yield — but **only where the OCR kept
  the table's columns with its rows**; a **demolition in a draft EIR is a
  proposal**, so it is a site-history finding until a later record states it in
  the past tense; **the parcel's build year has to be compared with the fact's
  date before the description is written**, because most of these facts land on
  the page of the tower that replaced the building they describe; and the
  **pre-1910 renumbering guard is overridden by the record's own block and lot**,
  not by the street number.)

  **2026-09-04**, third run: the 1983–1991 downtown and South of Market projects,
  19 documents, 110 findings, 77 resolved, 59 published on 44 pages. What it
  learned: **a report's printed block and lot belong to its own site**, so
  attaching them to the twenty buildings it rates around the block turns the
  resolver's parcel check into noise; **several parcels can be one building**,
  and the roll says which by filing them all at one address with no build year,
  which is what separates the two buildings the 505 Montgomery project kept from
  the seven lots of the tower; **a scrambled site table is readable because these
  documents restate it in prose**, building by building, in their impacts
  chapter; and **the pre-1910 guard is wrong about a modern survey of old
  buildings** — it refused ten findings here and nine were resolved by hand on
  the roll year and the record's own parcel.)

  **2026-09-04**, fourth run: the address-titled projects of 1995–2011, 37
  documents, 147 findings, 96 resolved, 72 published on 43 pages. It finishes the
  address-titled set. What it learned: **the historian's report bound into the
  appendices is where the dates are** from about 2000 onward, and it outranks the
  chapter that summarises it; **a surface-lot project yields nothing**, and its
  initial study says so on page one; **two projects prepared for one rezoning
  share a report**, so 300 Spear Street's findings are 201 Folsom Street's; **a
  retired street number usually resolves through the project's own merged
  parcel** rather than dying on the street; and **the roll's later year is a
  demolition on some of these parcels and a conversion on others**, which the
  project description itself distinguishes.

  **2026-09-05**, fifth run: the triage of all 617 project-titled documents, and
  the first batch out of it — the named single-site projects of 1974–1982, 36
  documents, 59 findings, 43 resolved, 39 published on 20 pages. What it learned:
  **the filter that defined the address-titled set was a filter on title shape and
  not on the documents**, and 212 single-site reports fall outside it, 162 named
  after the developer's project and 50 printing their address later in the title;
  **the group predicts the yield and the size does not**, so a thousand-page area
  plan gives eighteen numbered mentions and a five-hundred-kilobyte single-site
  DEIR gives five dated buildings and four architects; **the pre-1978 reports
  predate the historic-resources chapter** and answer the question in a sentence,
  which is where nine of this batch's ten empty documents come from; **a merged
  downtown parcel keeps one of its old street numbers**, so thirteen findings the
  resolver refused for having no EAS record resolved on the block the report
  prints on its own first pages; and **`seed-list` corrects a path the resolver
  formed**, which is how 46 Kearny Street's fact reached the page its parcel
  actually has.)

- **Verified:** 2026-11-30 (`st-peters-technical-memo-2007`: ESA's draft
  historic resources technical memorandum for the St. Peter's Church
  relocation project, `stpetersepiscopa2007sanf`, SFPL copy. 3 facts on 420
  and 430 29th Avenue that the project's DEIR batch did not carry: the 1913
  builders Brandon & Lawson, the 1989 nave damage, and the rectory's 1921
  architect H. G. Bauman and builder Meyer Bao. The 2008 evaluation response
  (`stpetersepiscopa2320sanf`) adds nothing.)
- **Verified:** 2026-11-30 (`ferry-building-complex-eir-1982`: the Ferry
  Building complex DEIR, EE 81.63, October 1982, `ferrybuildingcom1982sanf`.
  Its Appendix C chronology restates the 1978 Page guidelines (used under
  historic-structure-reports); 3 facts it adds: the 1927 gallery-bay second
  floor and the 1961-62 flat deck on the Ferry Building, and the 1918 second
  floor on the Agriculture Building. Conflict noted in that page's unknowns:
  this EIR names the 1933 tenant as the U.S. Department of Agriculture.)
- **Verified:** 2026-11-30 (`court-of-appeals-hearing-1992`: transcript of
  the GSA's Section 106 public information meeting of November 16, 1992 on
  the Post Office and Court of Appeals at 7th and Mission,
  `rehabilitationre1992maes`. 2 facts on 95 7th Street: the 1989 closure and
  the 1990 choice of Skidmore, Owings & Merrill for the base-isolation
  repair. The rest is public comment.)
- **Verified:** 2026-11-30 (`levis-plaza-1978`: Appendix B of the Levi's
  Plaza EIR, Roger and Nancy Olmsted with Allen Pastron, *Report on
  Historical and Archaeological Resources*, 23 June 1978, SFPL copy
  `levisplazareport2319olms`, found in a sweep of the SFPL collection. Read
  whole. 8 facts on 2 pages: the Gold Rush Pioneer and Union warehouses on
  "Block A" (1155 Battery: Griffing's rubble warehouse of 1851, whose wall
  stopped the 1906 fire and survived its 1954 demolition) and Griffing's
  and Flint's warehouses and the Italian Swiss Colony building's capacity,
  rail spur and enlargement on "Block B" (1265 Battery). The report's
  Blocks A-F are Levi Square's own lettering: A is 0107, B is 0084. Cargo
  West and the Italian Swiss Colony's founding were already on their pages
  from the Landmark 102 and 104 reports. Block C east of Battery (Cowell's
  wharf, the Vorpal Galleries, the Sperry-Abbott Building of 1915 by George
  Wagner) has no page. Script: `/mnt/project-files/sfpl-sweep/levis_plaza.py`.)
