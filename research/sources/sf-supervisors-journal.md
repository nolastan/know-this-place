# sf-supervisors-journal — Journal of Proceedings, Board of Supervisors (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-supervisors-journal-<meeting date>`, e.g. `sf-supervisors-journal-1971-03-29`.
>
> - **Kind:** printed minutes of the Board's meetings (scanned, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — scanned volumes in the SFPL collection, no index on the web.
> - **Coverage:** 157 volumes 1906–1999 on IA (`sanfranciscopubliclibrary`). 1967–1997 (71 items, volumes 62–92) read for zoning actions at an address on 2026-11-26. 1946–1966 (22 items, volumes 41–61) read the same day for every measure at a numbered address (`board-actions-1946-1966`). 1926–1931 (vols 21–26) read on 2026-11-28 for the Board's garage, filling-station and parking-station permits (`board-permits-1926-1931`). 1926–1945 (vols 21–40) read the same day for every other measure at a numbered address (`board-measures-1926-1945`). 1906–1925 (vols 1–20, all but vol 6 of 1911, which is not on IA) read on 2026-12-15 for every measure at a numbered address (`board-measures-1906-1925`); 1967–1997 read again on 2026-12-23 for every other measure at a numbered address — the city's leases, sites approved for clinics, purchases, transfers and sales (`board-measures-1967-1997`) — and for condominium map approvals, 1975–1997 (`board-condo-maps-1975-1997`).
> - **Local corpus:** `research/corpora/sf-supervisors-journal/` (IA `_djvu.txt`, one per item)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The Board's own record of every meeting. For buildings, three
  kinds of entry: (1) **Zoning Map ordinances on final passage** — "Ordinance
  adopting Zoning Map amendment, changing use classification of property at
  2374 Eighteenth Avenue from R-2 to C-2 … File 36-71-4, Ordinance No. 159-71
  Finally passed"; (2) **appeals from the City Planning Commission** —
  conditional uses, reclassifications, a landmark refusal (the Goodman Building,
  1975), a Certificate of Appropriateness (Old Fire Station No. 2, 1983) — with
  the Board's vote; (3) landmark designation ordinances, which
  `article-10-landmarks` already carries and which are left out here.
- **Getting at it:** item ids from
  `https://archive.org/advancedsearch.php?q=collection:sanfranciscopubliclibrary+AND+title:(journal+of+proceedings)&fl[]=identifier,date&rows=500&output=json`.
  The volume number plus 1905 is the year (vol. 66 = 1971); from 1975 a year is
  split into two to four items (`journaljanjuneofproceed70sanfrich`,
  `journalofmayaugproceed81sanfrich` …). The `journalofproceed19NNsanf` items
  are not the Board's journal (one is the Police Commission's); skip them.
  OCR from about 1985 on double-spaces every word; collapse whitespace first.
- **Reading an appeal:** from about 1980 an appeal is decided by a pair of
  motions, "approving decision" and "disapproving decision", one adopted and
  the other tabled, then a "Motion adopting findings" a week later. The verdict
  word nearest the file number is often the companion motion's, so every
  appeal was read by hand (`OV.py`). An appeal needs eight votes to overturn
  the Commission (the Chair says so in 1972); "Refused adoption, 6 to 5" means
  the Commission's decision stood. "Disapproving decision … and granting
  conditional use permit with conditions" is the Board granting with its own
  conditions, not a reversal. Dates: the running heads carry the meeting date,
  but OCR sometimes misreads the year (1981 for 1988); check it against the
  file number's year.
- **Cautions:** Appellants, owners and speakers are named; leave them out.
  Supervisors are named in every vote; give the count only. A rezoning of a
  whole block front is written as the range on the first-numbered building.
  Scripts: `/mnt/project-files/sf-supervisors-journal/` (`extract.py` →
  `decide.py` → `cases.py` → `gen.py` → `OV.py` → `convert.py` → `publish.py`).

- **1946–1966: what the volumes hold.** Before 1960 a rezoning is almost
  always written by frontage or by lot and block ("south side of Jerrold
  Avenue, 275 feet from Phelps"), so the zoning yield before 1960 is nearly
  nil; numbered addresses appear in zoning titles only from the 1960 Planning
  Code on. The address-dense measures are instead the city's own **leases**
  ("Authorizing lease of ground floor space at 498 Sanchez Street, required
  for the Noe Valley Health Center"), purchases, sales of surplus property,
  and appropriations for work on city buildings. The lease titles name the
  lessor, usually a private person: cut it from `raw.text` and the page;
  firms and public bodies (Kohler & Chase, the Red Cross, the Housing
  Authority, the Regents) may be named. Before 1949 the measure is printed in
  full under its title ("Proposal No., Resolution No. … Resolved …"), and the
  body carries the floor, term, rent and purpose; from 1949 a title, "File No.,
  Resolution No.", a bracketed note and the vote. A blank "Resolution No." means
  the measure was not adopted at that meeting.
- **Dates:** take the meeting date from the upper-case running head ("MONDAY,
  OCTOBER 24, 1966"), never from a date in the text — continuances and hearing
  dates ("continued to Monday, November 7, 1966") are written in the same form
  and moved 19 of 448 dates when matched case-blind.
- **A list keyed by company is not a list of sites.** The 1953 firehouse bond
  appropriation (Ordinance No. 7953) lists "land purchases for new sites for:
  Engine 39 — 1091 Portola Drive; Engine 13 — 1458 Valencia Street …"; those are
  the companies' existing firehouses, not the sites bought. Declined.
- **Scripts** for 1946–1966 (scratch, not in the repository): a title scan for
  street number + street over every measure-shaped paragraph, then a reader
  that prints each measure from its title to its "Adopted by"/"Finally passed"
  line.

- **Verified:** 2026-11-26 (volumes 62–92 searched; 160 findings in
`board-actions-1967-1997`.) 2026-11-26 (volumes 41–61, 1946–1966: read 22
items, 448 address-bearing measure titles over 157 addresses, found 93
findings, resolved 63, published 60 on 53 pages, 4 seeded; 3 declined, 9 held,
21 not placed. Learned: the leases are the yield, not the zoning; where a
building replaced the one leased (68 Post, 1255 California) the entry says "the
building then on this lot"; 45 Hyde Street was the Main Library Annex on the
Asian Art Museum's parcel, demolished 1997; one held fact of the 1967–1997
batch, 2232 Webster's 1967 rezoning, was taken up on a page seeded here.)

- **1926–1931: the Board's own use permits.** Until the City Planning
  Commission took them over (the last in vol. 26, 1931), the Board granted
  "revocable at will" permits by resolution to operate a public garage, an
  automobile supply station (a filling station) or an automobile parking
  station, and to transfer one to a new operator. Each resolution appears
  twice: passed for printing under the day's new business, adopted the next
  week under **Unfinished Business**; the section a resolution falls in is
  its status (`permits.py` marks N/U), and a grant seen only once under N is
  dropped. About a third give a street number; most filling stations are
  "the northeast corner of X and Y", placed with `corner.py --json` only where
  one parcel on the quadrant lies within 80 ft of the crossing and 25 ft
  nearer than the next (23 of 193); offsets along a block face were not
  extracted. One fact per site and use, the earliest adopted grant or
  transfer. Permittees are individuals and are left out; a garage's own name
  ("Granada Garage") is kept. Where the roll's building is more than four
  years younger the entry reads "This site previously held …". Laundry,
  dyeing-and-cleaning, oil-tank and boiler permits run through the same
  volumes (laundries also 1906–07) and were not extracted: hundreds a year,
  each naming a private permittee, one thin fact apiece. Scripts:
  `/mnt/project-files/sf-supervisors-journal/early/` (`permits.py` → `mk.py` →
  `resolve_eas.py` → `corners.py` → `publish.py`).
- **1932–1966 rezonings by frontage:** a scan of vols 27–61 for rezonings and
  Planning appeals near a street number found 83 numbered addresses in 35
  volumes; the rest are corners and frontages ("the northwesterly corner of
  37th Avenue and Taraval Street for a distance of 100 feet"). Not pursued.

- **Verified:** 2026-11-28 (volumes 21–26, 1926–1931: 1,256 permit
  resolutions → 315 sites with an adopted grant → 67 published on 67 pages
  (19 framed as an earlier use of the site), 20 held, 228 not placed.)
- **1926–1945: the other measures.** A scan of every title that follows a
  blank line, ends in a period, is mostly capitalised and carries a street
  number (`early/titles.py`) gives about 1,650 lines over vols 21–40, nearly
  all noise: the Recorder's imprint, letterheads, election-officer lists, the
  1937 business-licence roll, and the permits already taken. About sixty are
  measures, read one by one: the city's leases for public use (two 1935
  storefront library reading rooms, WPA and NYA projects, 1943–45 air-raid
  warden, war-housing and teen-age centres), city-owned houses sold for
  removal ahead of street openings, The Emporium's 1932 bridge and subway
  across Jessie Street, the municipal kitchen for the unemployed at 52 Ritch
  (1931–33), the German consulate at 2090 Jackson (1941), and the Mayor's
  annual report for 1942, printed in the Journal of 25 January 1943, which
  lists the buildings the federal government leased or bought for the war.
  **Nuisance abatements** (about fifteen, 1932–43) are bare declarations
  with nothing about the premises; left out. A lease to the city names an
  individual lessor; left out, a company lessor (Daily News Company,
  Arrillaga Musical College) kept where it tells what the building was.
- **Verified:** 2026-11-28 (volumes 21–40 measures: 46 findings, 27
  resolved, 23 published on 23 pages, 2 held, 1 declined as already on the
  page, 1 left unplaced by hand (60 Harold, a house moved off land taken for
  Mount Vernon Avenue); 19 at numbers the city no longer has.)

- **2026-11-28, held facts taken up:** parcel 3722126 (199 New Montgomery)
  got a page, so its two held permits were published as site history: an
  automobile parking station on the corner (30 April 1928) and a gasoline
  filling station (22 April 1929).

- **2026-11-28, not pursued:** volumes 1–2 (1906–07) sampled: post-fire
  resolutions and permits for temporary buildings, almost none at a lot that
  still holds the same building.
- **2026-12-01, laundry permits 1926-1931:** "Resolved, That X be and is
  hereby granted permission ... to maintain and operate a laundry at 570
  Waller street." 95 grants in vols 21-26 (none from 1932, when the new
  charter moved permits away from the Board); placed by EAS where the roll
  year is no later than the grant: 14 published, 14 held
  (`laundry-permits-1926-1931.json`; `early/laundries.py`, `early/pubjl.py`).
  Permittees are left out; a laundry's own name is kept. Continues the
  Municipal Record's 1908-1925 laundry permits.
- **Verified:** 2026-12-05 (the Board's own meeting minutes, July 2016 to
  April 2026, from sfbos.org: 395 meetings, 3,414 address-bearing file
  items, 367 findings from templated final actions (landmark designations,
  Mills Act contracts, rezonings and special use districts, appeals with the
  vote, liquor-license findings, city purchases and leases, housing revenue
  financing). 244 published, 24 pages seeded where a held Planning
  Commission, HPC or other fact paired up, 67 held, 39 declined as
  designations the page already had. File `board-minutes-2016-2026.json`;
  corpus `research/corpora/bos-minutes/`; scripts
  `/mnt/project-files/bos-minutes/` (extract.py, build.py, publish.py,
  seed.py, uptake.py). 1998 to mid-2016 minutes are not on sfbos.org's list.)
- **Verified:** 2026-12-05 (minutes of October 2009 to December 2013, from
  the archived site's full-board meeting archive,
  `sfbos.archive.sf.gov/ftp/meetingarchive/full_board/meeting.aspx-page=2315&subpage=<year>.html`,
  which lists minutes PDFs only for those years; 1998-2009 and 2014 have
  agendas only. 161 meetings, 124 findings with the same templates: 95
  published, 4 pages seeded from held Planning Commission pairs, 26 held,
  4 declined as designations already on the page.
  `board-minutes-2009-2013.json`.)
- **Verified:** 2026-12-05 (the years with no minutes PDF, 1998 to
  September 2009 and 2014 to June 2016, from the City's Legislative
  Research Center through its public Legistar web API:
  `https://webapi.legistar.com/v1/sfgov/matters?$filter=MatterIntroDate ge datetime'YYYY-MM-DD' ...`
  pages of 1,000, with file number, title, status, passed date and
  enactment number; each finding cites the record's
  `sfgov.legistar.com/LegislationDetail.aspx?ID=<id>&GUID=<guid>` page.
  The matter's `MatterBodyName` is its last committee, not the Board, so
  do not filter on it. The `/histories` endpoint answers 500, so votes are
  not available; appeal outcomes come from the motion's verb. 31,403
  matters fetched, 17,089 passed in the gap; 143 findings (appeal motions
  on conditional uses and environmental review, landmark and landmark-tree
  designations, landmark initiations, Mills Act contracts, rezonings and
  SUDs naming one street address): 86 published on 81 pages, 9 declined as
  designations already on the page, 33 held, 6 pages seeded from held
  pairs. `board-legislation-1998-2016.json`; scripts
  `/mnt/project-files/bos-legistar/` (fetch_matters.py, classify.py,
  build.py, publish.py). Second pass, `board-legislation-1998-2016b.json`
  (build2.py, publish2.py): Mills Act contracts titled only "historical
  property contract" (pre-2010) and City purchases of one property,
  hand-read from title searches; 22 findings, 16 published, 2 pages
  seeded (4 Guy Place, 1101 Connecticut), 2 addresses retired. Sellers
  who are people are never named. Leases, `board-legislation-leases-1998-2016.json`
  (build3.py, publish3.py): 47 hand-described single-property leases (City
  departments and branch libraries as tenant, DPH master-leased hotels,
  Redevelopment/Successor Agency ground leases for affordable housing, Port
  and SFMTA leases); 34 published, 5 pages seeded from held pairs (255
  Fremont, 280 Beale, 730 Eddy, 365 Fulton, 1 Newhall). Office-suite
  leases and renewals left. Liquor-licence PCN resolutions,
  `board-legislation-liquor-1998-2016.json` (build4.py, publish4.py):
  templated from the titles as in board-minutes-2016-2026, d.b.a. only and
  only when not a person's name; licensee names are scrubbed from the raw
  text too. 136 findings, 106 published on 100 pages, 5 seeded from held
  pairs, 20 held. Condominium final maps 1998-2018,
  `board-final-maps-1998-2018.json` (fetch_matters2.py for 2016-18; the
  Legistar API holds Board matters only to 2018; build5.py, publish5.py):
  motions approving the final map of a condominium project at one address,
  with units and type from the title. 436 findings, 143 published, 269
  held; 56 pages seeded where a held fact from another source waited (Fable's
  B&EN/B&IN/DPB/Edwards parcels and the predecessor and condo cases left
  in the 2026-12-05 pairs round excluded).)

- **1906–1925: what the volumes hold.** The early volumes **are** on the
  Internet Archive as `journalofproceed01sanfrich` (April–December 1906),
  `journalofproceed02sanfrich` (1907) and `journalofproceed<year>sanfrich`
  for 1908–1925, except 1911. The dossier said for months that vols 3–20
  were missing; an `advancedsearch` on the collection with `fl[]=volume,year`
  lists them. (`journalofproceed59sanfrich` is the 1964 volume, mis-dated
  1906 in its metadata.) The `_djvu.txt` downloads stall: fetch with
  `curl -C -` in parallel and retry on a 500.
  The yield: (1) **the city's own quarters**, densest in 1906–1916 when it
  had no City Hall: 2511–2513 Sacramento five days after the fire, Oakwood
  Hall at 1805 Divisadero for the Police Courts, the Hall of Justice built
  and leased at 32 then 64–70 Eddy (the lease itself gives no number; the
  rent warrants do, and the number changes in mid-1907), and the Whitcomb
  building at 1231 Market as City Hall 1912–1916 (EAS files it at 1215);
  (2) **Board permits for a use** — undertakers (1906 a whole spring of
  them, re-granted en bloc on 4 June 1906), hospitals and sanitariums,
  veterinary hospitals, boxing at a club's gym; (3) **auctions of
  city-owned houses for removal** on land bought for schools, playgrounds,
  the Twin Peaks tunnel and the Market Street extension — nearly 300 rows,
  almost none placeable, because the lots were merged into the school or
  street; where the roll dates today's building before the sale the entry is
  left unplaced, since the record says that building was removed;
  (4) **named halls**, from the masquerade-ball and dance-hall permit lists.
  Most of the famous ones already had pages saying more; four of seven
  readers took the hall names and three skipped them, so the 1909–10 and
  1915–1921 lists are not read for halls.
- **Cautions, 1906–1925:** the index pages and budget tables fill most
  candidate windows (page numbers run into street names: "1086 Seventeenth
  Street"); every resolution prints twice, passed for printing and then
  adopted a week later, so count only the adoption; house numbers in a list
  are abbreviated ("Nos. 402, 06 and 08 Church") and garbled in runs; a
  letterhead address (Public Works at "995" and "955 Market") is not an
  occupancy. Pre-1910 numbers were resolved by hand only in the Mission and
  the Western Addition (whose numbers were today's by 1899) where the roll
  dates the building before the record, and in the burned district where the
  roll's year is within three years before it. Scratch: the window scan
  (`cand.py`) and the readers' brief, not kept.
- **Verified:** 2026-12-15 (volumes 1–20 less 6, 1906–1925: 1,938 candidate
  windows read by seven readers under one brief → 584 findings, 115 resolved
  (18 by hand past the renumbering guard), 64 published on 59 pages, 8
  pages seeded, 51 declined; 469 unresolved, mostly houses auctioned off
  school and street land and numbers the city no longer has. Two held facts
  on seeded parcels taken up: 1531 Golden Gate's 2007 LPAB approval and 1440
  Clement's 1919 alteration, read against the page image.)

- **1967–1997: the other measures and the condominium maps** (2026-12-23).
  65 items re-fetched (`journalofproceed93sanfrich`, catalogued as 1994, is
  the first half of 1998 and was left to the Legistar batches). Scripts are
  committed, for once: `research/tools/sf-supervisors-journal/` (`scan.py` →
  `maps.py` for the condominium maps; `scan.py` → `measures.py` → `leases.py` → `curate.py`
  for the rest; `publish.py` writes the pages and holds the unpaged; `reapply.py` re-adds them to a page after a merge conflict).
  `scan.py` keeps every paragraph that opens "Resolution", "Ordinance" or
  "Motion" and carries a street number, with the block that follows it up to
  the next measure: 3,311 titles.
  - **Condominium maps.** Until about 1983 the Board approved a map by
    resolution ("Resolution approving map of 637 Powell Street, a
    condominium"), then by motion ("Motion approving final map of …, a
    condominium subdivision/project"); from about 1990 the title adds "being a
    resubdivision of Lot N in Assessor's Block M", which `maps.py` keeps as the
    recorded block and lot. 547 approvals, 475 with an adoption in the record,
    451 addresses: 175 published on 174 existing pages, 247 held for a page, 1
    declined (3620 19th Street, whose 1981 map the roll's 2008 building
    replaced), 28 unresolved. A page often already has the Planning
    Commission's tentative-map approval of a year before: that is a separate
    event, not a duplicate. 830 and 840 Lake Street share a page and had a map
    each; the 840 entry names its lot.
  - **Leases.** From 1967 a lease title reads "Resolution authorizing
    (extension of | renewal of | amendment of)? lease of real property at
    <address> (from <lessor>, lessor,)? for (use by)? <department>". The
    lessor is usually a person: `curate.py` redacts every lessor from
    `raw.text` (OCR spells "with" as "vnth", "Mith" and ">vith"; the redaction
    catches those), and only public bodies (the School District, Hastings,
    the California Hall Association …) are named in a description. One row
    per building and department: the earliest adopted new lease, otherwise
    the earliest extension. 480 adopted lease titles → 284 drafts, 21 naming no
    use dropped. The template's wording was fixed by hand where the title was
    garbled (`FIXD`, keyed by address and date).
  - **The rest, read by hand:** about sixty "Resolution approving <address> as
    site for use as a mental health facility / substance abuse facility by
    <agency>" (1978–1987, the Department of Public Health's contract
    programmes), the city's purchases and transfers of jurisdiction, open-space
    acquisitions, Redevelopment sales for low-income housing, the naming of
    the Hall of Justice (1994) and the 1994 move into the Veterans Building.
    Assessment-cost confirmations for code-enforcement work on private
    buildings, nuisance abatements, liquor-licence findings, street closings,
    tax cancellations and janitorial-contract certifications were left out.
  - **Cautions.** (1) The dates. The volumes from about 1985 print the running
    head in title case ("Monday, May 6, 1996"), and the text is full of other
    dates in the same form ("the Journal of Proceedings for Monday, April 15,
    1996"); take a head only from a line that holds nothing else, and only in
    a year the item's heads mostly carry — a case-blind match put 1984
    measures in 1964. (2) Dehyphenate only a lowercase letter, hyphen, newline,
    lowercase letter: joining every line-final hyphen swallowed the running
    heads in the 1990s volumes (7 heads found in an item that has 261). (3) A
    1990s title is often cut by a blank line before the department ("for the
    Department of" / "Public Health"); read the purpose from the title plus
    its continuation up to the file number. (4) An extension or renewal of a
    lease the 1946–1966 batch already put on the page is declined: three were.
    (5) EAS places many department leases on the big parcel's page (25 Van
    Ness on the Masonic Temple, 11–35; 170 Fell and 275 Hayes on the High
    School of Commerce, 135 Van Ness; 401 Van Ness on the Veterans Building,
    301–401); check the page's address range before trusting the path.
- **Verified:** 2026-12-23 (volumes 62–92, 1967–1997, 65 items: 3,311
  address-bearing measure titles; condominium maps 451 findings, 176 resolved,
  175 published on 174 pages, 247 held; other measures 1,038 titles, 911 after
  duplicates, 338 findings, 254 resolved, 246 published on 151 pages, 8
  declined, 45 held. 325 pages gained an entry; none seeded.)

