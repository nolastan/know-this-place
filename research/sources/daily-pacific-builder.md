# daily-pacific-builder — *Daily Pacific Builder* (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id `daily-pacific-builder`.
>
> - **Kind:** newspaper page images · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — see the register for what that rates.
> - **Coverage:** read from 23 May 1945 to 18 July 1947 (four volumes, 350 issues): 1,009 facts on 903 pages (377 seeded), 2,046 held for a page. Read from 2 January to 30 April 1907 (one volume, 100 issues): 345 facts on 322 pages (101 seeded), 74 held. Read from 7 January to 27 August 1908 (two volumes): 546 facts on 502 pages (189 seeded), 211 held; from 1 September to 30 December 1908 (the end of the reel): 345 facts on 322 pages (87 seeded), 110 held. Read from 3 to 22 June 1910 (the start of the 1910 reel): 49 facts on 46 pages (14 seeded), 16 held; from 23 June to 3 August 1910: 86 facts on 83 pages (19 seeded), 48 held; from 5 August to 30 September 1910 (the end of the reel): 94 facts on 75 pages (19 seeded), 53 held. Read from 4 January to 28 February 1911 (the start of the 1911 reel): 62 facts on 53 pages (11 seeded), 63 held; from 1 March to 1 May 1911: 111 facts on 94 pages (24 seeded), 96 held; from 2 May to 30 June 1911 (the end of the reel): 124 facts on 102 pages (19 seeded), 75 held. Read from 2 January to 31 December 1912 (both reels, six batches): 634 facts (519 pages counted batch by batch, 129 seeded), 385 held. Every reel on the Internet Archive is read; the 1 September 1910 issue is not on its reel. See the `Verified:` lines.
> - **Local corpus:** `research/corpora/daily-pacific-builder/`
> - **Claimed:** nothing: every reel is read. The placed-and-held rows are **not** claimed: they stay logged and unpublished until another fact gives the parcel a page, and whoever seeds that page takes them up (`check.py --held <manifest>`; [AGENTS.md](../AGENTS.md#facts-held-for-a-page)).
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the San Francisco construction daily (F. W. Dodge group in the
  1940s), published every weekday. Page 4 of each issue, "Building Permits,
  Contracts, Recorded Notices", opens with **"Building Permits, $1,000 and
  Over, Applied For — San Francisco County"**: a short index (number, owner's
  surname, contractor, amount) and then one block per application with the
  kind of work, the location (a street number, a corner, or a lot line such as
  "E 31st Ave 150 N Moraga"), the owner, the builder, the architect or
  engineer, the cost and the city's application number. The blocks carry an
  item number until 11 December 1945 and none after. A second list of
  permits under $1,000, signs and billboards follows and is not read. From
  1 February 1946 the page changes: "Building Permit Applications", $500
  and over, one short paragraph a permit with no application number, and
  after it "Building Permits Granted", which repeats the applications a few
  days later and is not read (it is a second reading where the first is
  doubtful). No
  other source on the site covers the city's permits of 1945–1947; the city's
  own permit data begins decades later.
- **Where:** Internet Archive, microfilm scanned for the San Francisco Public
  Library, twelve items: `dailypacificbuil1945fwdo` (23 May – 28 December
  1945, 667 leaves), `dailypacificbuil1946fwdo` (January – March 1946),
  `dailypacificbui41946fwdo` (April – December 1946),
  `dailypacificbuil1947fwdo` (January – 18 July 1947), and the earlier run
  `dailypacificbuil1907fwdo`, `dailypacificbuil1908fwdo`,
  `dailypacificbui51908fwdo`, `dailypacificbui91908fwdo`,
  `dailypacificbuil1910fwdo`, `dailypacificbuil1911fwdo`,
  `dailypacificbuil1912fwdo`, `dailypacificbui71912fwdo`. Reader link
  `https://archive.org/details/<id>/page/n<index>/mode/1up`; page image
  `https://archive.org/download/<id>/page/n<index>_w2800.jpg`.
- **How to get at it:** **the OCR cannot be used for the permit columns**
  (small type on dark film: names, numbers and costs come out wrong more
  often than right). The OCR's word boxes are still good for geometry and for
  the date in the page head. So: `<id>_djvu.xml` for the line boxes; find the
  permit pages by the page-4 banner and a look at the thumbnails; cut the
  first column of each into three strips set side by side under the date
  head; read every block from that image into a plain transcript, one line a
  permit.
- **Method:** the transcript is placed with the `building-industrial-news`
  engine: a lot line is built from the block corner on the DPW centrelines
  against today's parcel shapes and accepted where it starts on a lot line of
  today; a corner is taken where the page gives its compass point; a street
  number is matched exactly in `sf-eas-addresses`, or, where it has no row,
  taken where it falls inside the address range the assessor roll gives one
  parcel. A new building is accepted where the roll dates the parcel's
  building from the year before the permit to three years after; an
  alteration where the roll dates it before the work. Held back: a dwelling
  on a parcel whose roll use is not residential, a storey count two or more
  away from the roll's, an application for several buildings whose printed
  locations do not add up to the number applied for, and a relisting of the
  same application within three weeks. Minor work (walls, fences, sheds,
  incinerators, temporary platforms) is skipped. Scripts are in the project's
  shared files under `daily-pacific-builder/` (not in the repository):
  `scan.py`, `col.py`, `parse.py`, `conv.py`, `dplace.py`, `dpick.py`,
  `dpub.py`, `dtakeup.py` (this source's own held rows, once the parcel has
  a page), with `seedprep.py` and `refile.py` from
  `building-industrial-news/`. **Those scripts are not in the repository, so a session
  without the shared files cannot run them.** A cloud run of 1 December 2026
  rebuilt the paragraph pipeline on `corner.py` and committed it as
  [`tools/dpb/`](../tools/dpb/README.md), reader brief included; since 2 December 2026 it takes the reel year (`DPB_YEAR`) and item (`DPB_VOL`), and the 1910 reel runs on it.
- **People:** architects, engineers, builders and firms are published.
  **Owners who are private individuals are never published and never
  recorded**: the transcript marks them only as private. Where the page says
  the owner is the builder and the owner is a private person, the builder is
  cut too, with one exception: a person who applied as owner and builder for
  new buildings three or more times in the volume is a builder by trade and
  is named as the builder. A contractor the page gives at the owner's own
  address, where the name is not a firm, is kept only if it is on two or
  more jobs in the volume. A firm or institution the page lists as owner is
  given as "listed as owner"; on an alteration that is often the tenant
  business, which is why the wording stays with the listing. Estates, trusts
  and pairs of surnames with nothing to show they are a firm are cut.
- **Citation label:** "Daily Pacific Builder, 5 September 1945", with the
  page link. Page source ids are `daily-pacific-builder-<issue date>-n<index>`.
- **Cautions:** the same list is sometimes printed twice (12 October 1945 is
  on leaves 427 and 431); an application is sometimes relisted a few days
  later with the kind of work reworded. The 7 November 1945 issue has no San
  Francisco list. On 4 December 1945 items 508–517 are under a flap on the
  film and cannot be read. The page's "St" is not reliable (Peralta Avenue
  is printed "Peralta St"), so the street type is ignored where the name has
  only one. About a quarter of the printed street numbers have no address
  row today, mostly downtown and in the Western Addition, where the
  buildings are gone. On 18 April 1946 a clipping was cut from the page
  before filming and most of the list is lost. The permit page is not
  always leaf 4k+1: Friday issues run to eight pages and the count slips.
- **Coverage, 1945** (`dailypacificbuil1945fwdo`, 23 May – 28 December 1945,
  150 issues): 1,250 permit applications read from the page images, 1,871 building rows; 1,551 placed on a parcel; 318 published on 301 pages, 108 of them seeded. Unfinished: 702 placed plain houses and small alterations held until the parcel gets a page, 126 held back by rule (applications whose locations do not add up, minor work, contradictions with the roll), 440 with a nearest parcel not accepted, 285 not placed.
- **Coverage, January to March 1946** (`dailypacificbuil1946fwdo`, 2 January –
  29 March 1946, 61 issues): 925 permit applications read from the page images, 1,390 building rows; 293 published on 274 pages, 113 of them seeded; three 1945 rows taken up on those pages. Unfinished: 447 held until the parcel gets a page, 90 held back by rule, 388 with a nearest parcel not accepted, 170 not placed.
- **Coverage, April to December 1946** (`dailypacificbui41946fwdo`, 1 April –
  24 June and five December issues, 52 issues): 485 permit applications read from the page images, 977 building rows; 139 published on 132 pages, 71 of them seeded; six January to March rows taken up on those pages. Unfinished: 360 held until the parcel gets a page, 165 held back by rule, 225 not accepted, 88 not placed. The reel has no issues for 1 and 9 May, 29 to 31 May, 13 to 20 June or July to mid December. The December issues are filmed as two-page spreads and the list moves about the page: find it by the OCR word "Applications" and follow the column, which can run on at the top of the next one.
- **Coverage, January to July 1947** (`dailypacificbuil1947fwdo`, 2 January –
  18 July 1947, 87 issues): 983 permit applications read from the page images, 1,467 building rows; 237 published on 228 pages, 85 of them seeded; ten held rows of 1945 and 1946 taken up on those pages. Unfinished: 559 held until the parcel gets a page, 127 held back by rule, 334 not accepted, 210 not placed. The reel has no issues for 25 April to 7 May or 20 June to 16 July. The whole volume is two-page spreads; the list can run over onto the first column of the next leaf (12 May, 6 June, 10 June), and some issues open with a relisting of the day before.
- **The 1907 volume** (`dailypacificbuil1907fwdo`) is a different paper in
  the same binding: four pages a day in the first winter after the fire.
  The list to read is **"Building Contracts — San Francisco County"**: the
  contracts recorded the day before (number, owner and contractor, the lot
  as "Natoma W 205 S 14th S 25xW 80", the work, architect, filing date,
  payments, total cost) and, in the same numbered run, short building
  notices ("Erect two-story frame flats", owner, architect, contractor or
  day's work, cost). It is read from the page image into
  `/mnt/project-files/daily-pacific-builder/t07.txt` (C contract, B notice;
  rows under $1,000 and rows with no location left out; private owners
  never written). Until 4 February the list is on the second leaf of the
  issue; from 5 February it sits in the left text columns and often runs
  on to the third leaf; from 18 March it starts on the front page. Entry
  numbers restart, so key on leaf and row. Chain, from the repo root:
  `place07.py` (reads the 1907 location layout, passes the printed lot
  size to the engine, tries renamed streets under today's name),
  `pick07.py` (sentences, grades, hold rules), `seedprep.py`,
  `check.py --held`, `seed-list`, `refile.py`, `dpub07.py`.
  **The Call's lists of the same recorded contracts are already on many
  pages** (`loc-sf-call-1907-…`): a contract the page already has is not
  published again, and where this source adds the architect only that line
  is published. Several trade contracts for one building filed on one day
  are one fact. A trade contract never sets a building's builder; an
  architect is credited only from an entry for a new building that gives
  its storeys. The "Building permits of over $1000 issued" lists were not
  read: the notices largely repeat them.
- **Coverage, January to April 1907** (`dailypacificbuil1907fwdo`, 2 January –
  30 April 1907, 100 issues): 2,220 rows read from the page images (1,175 recorded contracts, 1,045 building notices); 1,574 placed on a parcel; 345 facts covering 405 rows published on 322 pages, 101 of them seeded; six held facts of the two building weeklies and two of the 1945 volume taken up on those pages. Unfinished: 74 held until the parcel gets a page, 183 held back by rule (90 already on the page from the Call, 30 where the roll's storeys contradict the list, 27 not put into a sentence, 20 notices whose contract is the fact kept, 16 others), 909 with a nearest parcel not accepted, 646 not placed. The list of 28 February is torn off the film.
- **Verified:** 2026-12-14 (held take-up: 9 overdue held facts on parcels that now have pages, all read from the image when their batch was read. 8 published, among them Ralph N. Hart's 1907 apartment building at 1900 Leavenworth; 1 declined as a repeat of the Building and Industrial News permit already on the page.)
- **Verified:** 2026-11-27 (1907 volume: read 2,220 rows, resolved 345, published 345 on 322 pages; the sheet of 10 April re-read against the transcript, seven contracts, agreed on location, work, names and cost. 1945 volume: read 1,250 applications, 1,871 building rows, resolved 325, published 325 on 308 pages. January to March 1946: read 925 applications, 1,390 building rows, resolved 301, published 301 on 281 pages. April to December 1946: read 485 applications, 977 building rows, resolved 143, published 143 on 136 pages. January to July 1947: read 983 applications, 1,467 building rows, resolved 237, published 237 on 228 pages. Learned: read the
  permit columns from the image, not the OCR; two sheets re-read after the
  transcript was finished, 25 permits, agreed with it on every location,
  name and cost; the page's owner column sometimes names a person whose firm
  is the builder, so a firm that is owner and builder is published as the
  builder only; from February 1946 the granted list a few days later is a
  free second reading of a doubtful application.)
- **Coverage, January to April 1908** (`dailypacificbuil1908fwdo`, 7 January –
  28 April 1908, 63 issues): the front-page table "San Francisco County.
  Summary of building contracts entered into", read from the page images
  into `t08.txt` (2,060 rows; private owners never written). Placed with
  the Building and Industrial News engine (`conv08.py`, `place08.py`),
  graded by `pick08.py`, published by `dpub08.py`: 240 facts on 219 pages,
  80 of them seeded, 116 held; 72 dropped as already on the page from
  another source. Held facts of other sources on the seeded parcels taken
  up (5, plus 1 Building and Engineering News record read against its
  image). The two later 1908 volumes (`dailypacificbui51908fwdo`,
  `dailypacificbui91908fwdo`) are unread.
- **Verified:** 2026-12-01 (1908 January-April volume: the transcript was
  finished on 28 November and published on 1 December from it unchanged.)
- **Coverage, May to early June 1908** (`dailypacificbui51908fwdo`, issues of
  1 May – 8 June 1908, contracts 2057–2859): the same front-page table, read
  from the page images into `t08b.txt` (789 rows; private owners never
  written; the May 6 issue is not on the film). The table reprints the
  previous issues' rows, so each contract was read once, from the clearest
  issue; on several leaves the columns print half a row or a row out of
  line with the number column, and those rows were paired by counting from
  contracts already read (noted in the transcript). Placed, graded and
  published as January–April: 94 facts on 88 pages, 42 of them seeded, 40
  held; 11 dropped as already on the page from another source; 119 rows
  whose work was not put into a sentence (36 of them bare trade-code
  numbers). Unread: 8 June – 31 August 1908 in this volume, and the
  September–December volume (`dailypacificbui91908fwdo`).
- **Verified:** 2026-12-01 (May–June 1908: read 789 rows, resolved 94,
  published 94 on 88 pages; row pairing on the shifted leaves checked
  against contracts whose owner, architect and trade agree, e.g. 2609
  Jesuit Fathers' library, 2786–2787 Moffatt Estate Co., 2848 Crocker
  Estate Co. with L. P. Hobart.)
- **Coverage, June to mid-July 1908** (`dailypacificbui51908fwdo`, issues of
  9 June – 16 July 1908, contracts 2860–3509): the same table, read into
  `t08b.txt` from the clearest issue of each reprinted run (641 rows). From
  about 20 June every other leaf reprints the previous issue's table
  unchanged; those leaves were used only to settle misprinted or blurred
  rows and costs. Placed, graded and published as before: 81 facts on 77
  pages, 26 of them seeded, 19 held; 25 dropped as already on the page from
  another source; 113 rows whose work was not put into a sentence. One
  Building and Engineering News fact held for 1144 Vallejo Street was read
  against its page image and taken up. Unread: 16 July – 31 August 1908 in
  this volume, and the September–December volume.
- **Verified:** 2026-12-01 (June–July 1908: read 641 rows, resolved 81,
  published 81 on 77 pages; pairing on shifted leaves checked at rows whose
  owner, architect and trade agree, e.g. 3165–3167 and 3418 Hibernia with
  Albert Pissis, 3243–3245 and 3298–3300 the California Academy of
  Sciences with L. P. Hobart, 3351 the Palace Hotel with Trowbridge &
  Livingston, 3472 the Royal Insurance building with Howells & Stokes.)
- **Coverage, mid-July to late August 1908** (`dailypacificbui51908fwdo`,
  issues of 17 July – 27 August 1908, contracts 3510–4332, the end of this
  volume's film; leaf 409 is torn and leaf 413 is blank): 819 rows read the
  same way. From leaf 369 the front pages fall one leaf later. The 13 August
  contracts (4071–4107) are printed only in the table of 19 August, and
  4284–4292 only in that of 27 August; rows 4138–4160 are printed very
  faintly and were read from enhanced crops, with costs and names left out
  where they could not be read with confidence. Two rows whose work is not
  printed were left out. Placed, graded and published as before: 131 facts
  on 118 pages, 41 of them seeded, 36 held; 14 dropped as already on the
  page from another source. Two Building and Engineering News facts held for
  1474 Washington and 650 Broderick were read against their page images and
  taken up (the 1928 contractor, at the owner's address, was cut).
- **Verified:** 2026-12-01 (July–August 1908: read 819 rows, resolved 131,
  published 131 on 118 pages; pairing on shifted leaves checked at rows
  whose owner, architect and trade agree, e.g. 3793–3807 the Emporium with
  Lansburgh & Joseph, 3856–3864 the Western Methodist Book Concern with
  Meyers & Ward, 4091–4103 the two churches of the Roman Catholic
  Archbishop with Welsh & Carey, 4301 H. Geilfuss & Son on Main Street as
  3865.)
- **Coverage, 1–24 September 1908** (`dailypacificbui91908fwdo`, 1 September
  – 30 December 1908, 409 leaves, film burnt at the edges; issues of 1–24
  September, contracts 4419–4841): this volume drops the front-page summary
  table. Each issue prints an index (number, owner, contractor, amount) and
  then the contracts as numbered paragraphs under "Building Contracts" on
  the second page of the issue (leaves 8, 12, 16 … then 66, 70, 74 …), in
  the 1907 layout: location, work, owner, architect, contractor, filing and
  contract dates, payments, total cost. Small jobs are given only a cost and
  "Day's work". 413 rows read into `t08s.txt` in the 1907 transcript form
  and run through the 1907 pipeline (`place07.py`, `pick07.py`,
  `dpub07.py`). The hOCR locates the paragraph columns on the clearer
  leaves (`hcols.py`); faint leaves from 66 on were cut by hand from fixed
  boxes and contrast-stretched (`fcols.py`). Rows printed without a usable
  location (4648, 4660–4662, 4815) were left out, and corrections printed
  in later issues (4495, 4681, 4773, 4786, 4790) were taken into the rows
  they correct. 79 facts on 72 pages, 25 of them seeded, 20 held. Three
  facts held from other sources on parcels this batch seeded were read
  against their page images and taken up: Building and Industrial News,
  71 Edgar Avenue, 1911 (the cost is $500; the OCR's $9,300 was a misread),
  Building and Engineering News, 522 21st Avenue, 1931, and this source's
  own contract of 13 August 1908 at 615 12th Avenue. A Call contract of
  1899 held for the parcel of 1772 Union was not taken up. Unread: 25
  September – 30 December 1908 in this volume, 1910 and 1911–1912.
- **Verified:** 2026-12-01 (1–24 September 1908: read 413 rows, resolved
  79, published 79 on 72 pages; rows checked against each issue's index of
  owner, contractor and amount, e.g. 4519–4523 a brick residence on
  Washington with Ross & Burgren, 4740–4745 a seven-storey building on
  Geary with Meyers & Ward, 4761–4766 the Hobart Estate building on Grant Avenue, 4806–4810
  the Pacific Realty building at Post and Kearny with F. H. Meyer.)
- **Coverage, 25 September – 6 October 1908** (`dailypacificbui91908fwdo`,
  issues of 25 September – 6 October, leaves 86–126, contracts 4842–5087):
  read the same way, with full-column crops from fixed boxes on every leaf
  (`fcols.py`). Leaf 114 repeats the issue of 2 October (leaf 110) and was
  used only to check it. Two issues misprint the sequence: 30 September
  prints 4948–4971 as 4848–4871 and 1 October prints 4972–4976 as
  4872–4876; the rows are recorded with the numbers as printed. "Day's
  work" is carried in the contractor field (the owner builds), not in the
  work. Rows with no usable location were left out (4853, 4857, 4874,
  4879, 4923, 4940, 4994, 5006, 5025, 5030, 5033), as was 5036, the
  Southern Pacific hospital block bounded by Hayes, Fell, Baker and Lyon,
  which has no single parcel; 4997 repeats 4850. 231 rows, 39 facts on 38
  pages, 13 of them seeded, 14 held. A Victorian Alliance fact held for
  1679 McAllister (built 1889 for Silas M. Collins) was taken up when the
  1908 contract to alter and add to the flats there gave the parcel a page.
- **Verified:** 2026-12-01 (25 September – 6 October 1908: read 231 rows,
  resolved 39, published 39 on 38 pages; rows checked against each issue's
  index, e.g. 4959–4969 as printed 4859–4869, the Balfour Guthrie building
  on California with L. B. Dutton, and 5059–5087 of 6 October.)
- **Coverage, 7–15 October 1908** (`dailypacificbui91908fwdo`, issues of
  7–15 October, leaves 130–158, contracts 5088–5321): read the same way.
  Rows with no usable location or work were left out (5099–5100, 5158,
  5164, 5196, 5215, 5248, 5253, 5273, 5313, 5314); 5163 repeats 5087, and
  5172, the Cliff House contract of 8 October, is already on its page from
  the Call. 5261, 5297 and 5321 appear only in the index. 218 rows, 36
  facts on 34 pages, 8 of them seeded, 11 held. Two of this source's own
  held contracts were taken up with the pages this batch seeded (Second
  Avenue and B, 21 August; Duncan near Sanchez, 20 June).
- **Verified:** 2026-12-01 (7–15 October 1908: read 218 rows, resolved 36,
  published 36 on 34 pages; rows checked against each issue's index, e.g.
  5143–5151, the five-storey brick hotel at Geary and Van Ness with
  Cunningham & Politeo, and 5257–5260, the Academy of Sciences and M.
  Fisher buildings on Market.)
- **Verified:** 2026-12-01 (25 September – 5 November 1908, by a second,
  independent reading. A scheduled run read 25 September – 31 October from
  the page images, without knowing the batches above were being read at the
  same time, and published none of it. Its 660 contracts were compared with
  the merged batches. Where both readings placed a contract (73 times) they
  put it on the same parcel. 54 were placed only by the second reading and
  84 only by the first. The printed cost differs on 41: of the 423 in
  25 September – 15 October, 38 differ, so roughly one reading in ten
  disagrees on a figure.)
- **Coverage, 16 October – 5 November 1908** (`dailypacificbui91908fwdo`,
  issues of 16 October – 6 November, leaves 162–231, contracts 5322–5677):
  read the same way. From leaf 182 the contract columns sit further right;
  from leaf 194 each issue's contract page is a wide two-page spread, and
  the issue of 6 November (leaf 231) carries contracts 5634–5677. Rows with
  no usable location were left out (no distance or side given, a whole
  block, or a cross street cut off on the film: e.g. 5461, 5473–5474, 5480,
  5496, 5510, 5512, 5563, 5581, 5587–5589, 5601, 5604, 5646, 5663, 5670,
  5672, 5674–5675); 5462 repeats 5139 and 5491 repeats 5453. The issue of 27
  October reprints contract 4859 (the Balfour Guthrie building on
  California) as masonry work by the Lindgren Co. at $30,000; it is kept as
  a row of that issue. 323 rows, 64 facts on 59 pages, 17 of them seeded,
  20 held. Two held Building and Engineering News permits were taken up
  with pages this batch seeded (1225 Pine, 1921; 498 Eighth Avenue, 1925).
  A third, 602 Fourth (1916), was placed on 602 Fourth Avenue in the
  Richmond but reads as Fourth Street, so it was not taken up.
- **Verified:** 2026-12-01 (16 October – 5 November 1908: read 323 rows,
  resolved 64, published on 59 pages; rows checked against each issue's
  index, e.g. 5540–5543 and 5549–5550, the University Club at Powell and California for
  the Stanford trustees with Bliss & Faville, 5546–5547, the Palace Hotel
  roof and skylights, and 5634–5637, the San Francisco National Bank's
  reconstruction at California and Leidesdorff with D. H. Burnham & Co.)
- **Coverage, 6–20 November 1908** (`dailypacificbui91908fwdo`, issues of
  7–21 November, leaves 234–282, contracts 5678–5909): read the same way;
  the contract page is now every fourth leaf. Rows with no usable location
  were left out (no distance given, a whole block, the Rose Building with no
  corner, or too faint on the film: e.g. 5680, 5689–5690, 5741, 5743–5744,
  5766, 5826, 5838, 5842–5843, 5858, 5867–5869, 5882, 5887–5888, 5891,
  5893, 5896, 5907–5909). Contract 5816 was reprinted on 17 November as a
  separate painting contract on Leavenworth, not part of the Mocker Estate
  contract on Market, and is kept as corrected; 5818 (Twenty-eighth near
  Sanchez) was cancelled on 20 November and left out. 207 rows, 30 facts on
  29 pages, 5 of them seeded, 17 held. One of this source's own held 1947
  permits (531–533 Balboa) was taken up with a page this batch seeded.
- **Verified:** 2026-12-01 (6–20 November 1908: read 207 rows, resolved 30,
  published on 29 pages; rows checked against each issue's index, e.g.
  5773–5783, the Techau Tavern trades at Powell and Eddy for the Hopkins
  Investment Co., and 5894, the Elks building on Powell with Alex A.
  Cantin and the Webster-Mace Construction Co., $92,811.)
- **Coverage, 21–27 November 1908** (`dailypacificbui91908fwdo`, issues of
  23–28 November, leaves 286–302, contracts 5910–6025, with 5893 as
  corrected on 23 November): read the same way. Rows with no usable
  location were left out (e.g. 5938, 5944, 5970–5971, 5999, 6009–6011,
  6015). The issue of 26 November lists 6001–6010 by owner and contractor
  only, with "full particulars tomorrow"; they are read from the issue of
  28 November, whose film is faint (6001's cost is left blank). 108 rows,
  27 facts on 27 pages, 7 of them seeded, 6 held. One held Building and
  Engineering News permit (755 Webster, 1915) was taken up with a page
  this batch seeded; another (25 Sixth, 1914) was placed on 25 Sixth
  Avenue but reads as Sixth Street, so it was not taken up.
- **Verified:** 2026-12-01 (21–27 November 1908: read 108 rows, resolved 27,
  published on 27 pages; rows checked against each issue's index, e.g.
  5947, the Columbia Theatre on Geary with Bliss & Faville and the Ransom
  Concrete Co., $193,524, and 6001–6008, the seven-storey building at
  California and Kearny with Salfield & Kohlberg.)
- **Coverage, 28 November – 8 December 1908** (`dailypacificbui91908fwdo`,
  issues of 28 November to 9 December, leaves 306–338, contracts
  6026–6200): read the same way. Leaves 306 and 310 are faint film, read
  from autocontrast crops; most of 6026–6050 is illegible and left out.
  From 1 December each contract gives its filing date and payment
  schedule. The issue of 8 December numbers from 6142 again; the rows are
  keyed by leaf and line. 6091 is filed again as 6138 and counted once.
  Rows with no usable location were left out (e.g. 6063, 6065, 6067,
  6099–6100, 6169–6170). 144 rows, 23 facts on 22 pages, 6 of them
  seeded, 14 held. One held Building and Industrial News permit (1290
  Noe, 1911) was taken up with a page this batch seeded; read against the
  image its cost is $400, not the $1,000 of the OCR.
- **Verified:** 2026-12-01 (28 November – 8 December 1908: read 144 rows,
  resolved 23, published on 22 pages; rows checked against each issue's
  index, e.g. 6096–6098, the Y.M.C.A. at Golden Gate and Leavenworth with
  McDougall Bros., and 6192, a four-storey Class C building on Ellis with
  Alfred I. Coffey, $19,232.)
- **Coverage, 9–30 December 1908** (`dailypacificbui91908fwdo`, issues of
  10–30 December, leaves 342–402, contracts 6201–6514): read the same
  way. The reel ends with the issue of 30 December (leaf 406 is the test
  chart); no paper was issued on Saturday 26 December. Corrections in
  later issues were applied (6323's superintendent and cost, 6404's
  contractors, Connon & Hughes). Rows with no usable location were left
  out (e.g. 6206, 6228–6229, 6233, 6240, 6323, 6386–6388, 6395–6396,
  6497, 6504, the Palace Hotel mill work). 314 rows, 47 facts on 41
  pages, 6 of them seeded, 8 held. One of this source's own held 1946
  permits (2026 California) was taken up with a page this batch seeded.
- **Verified:** 2026-12-01 (9–30 December 1908: read 314 rows, resolved 47,
  published on 41 pages; rows checked against each issue's index, e.g.
  6505–6512, the Haas Realty Co. hotel on Powell south of O'Farrell with
  Herman Barth, and 6410–6418, the San Francisco Gas & Electric Co.
  office building on Sutter with Fredk. H. Meyer.)
- **Coverage, 3–22 June 1910** (`dailypacificbuil1910fwdo`, issues of
  3–22 June, contracts 2263–2416): the 1910 reel runs from 3 June to
  30 September. Each issue is a two-page spread; the San Francisco
  "Building Contracts" sit on the left page of the second leaf (8, 12,
  16 … 52), and from the 17 June issue on the following odd leaf (57,
  61, 65, 69, 73) after the Oakland edition's pages shifted the
  cadence. Long issues run onto the facing page. The leaf-48 issue
  (15 June) prints its numbers as 2304–2321, repeating earlier ones;
  they are kept as printed (keys use leaf and line). Corrections in
  later issues were applied (2356's contractor, John Fay; 2376's cost;
  2398's architect, C. O. Clausen). Sub-trade contracts on a building
  already listed (plumbing, elevator, heating, brick work) are not
  separate rows. 239 rows, 49 facts on 46 pages, 14 of them seeded,
  16 held; two held B&EN and B&IN permits (369 Frederick, 33 Fifth
  Avenue) were taken up with the pages this batch seeded.
- **Verified:** 2026-12-01 (3–22 June 1910: read 239 rows, resolved 49,
  published on 46 pages; rows checked against each issue's index, e.g.
  2355, the Golden Gate Avenue and Larkin hotel by W. D. Shea built by
  J. D. & J. S. Hannah for $78,877, and 2403, the Bush and Leavenworth
  Class C building by William Helbing.)
- **Coverage, 23 June – 3 August 1910** (`dailypacificbuil1910fwdo`,
  issues of 23 June to 4 August, contracts 2417–2950, leaves 77–217,
  every fourth odd leaf): same layout. Several issues correct an
  earlier entry (2612 is Devisadero and Sutter, not Bush; 2639 is a
  brick building; 2939 is three storeys and basement); the corrections
  were applied. The 27 July issue prints 2851 twice. Sub-trade
  contracts, signs and marquees are not rows; 2737, 2941 and 2853 were
  left out for a doubtful location. 465 rows, 86 facts on 83 pages, 19
  of them seeded, 48 held; three held facts (a 1945 Daily Pacific
  Builder permit at 4931 17th Street, a 1914 laundry permit at 311
  Fourth Avenue, and the Bay Guardian's 1981 CISPES office at 3410
  19th Street) were taken up with the pages this batch seeded.
- **Verified:** 2026-12-01 (23 June – 3 August 1910: read 465 rows,
  resolved 86, published on 83 pages; rows checked against each issue's
  index, e.g. 2623, the Golden Gate Avenue and Polk brick building by
  Theo. W. Lenzen for $43,505, published at 500 Golden Gate Avenue. The
  largest row, 2917, the Hearst Building at Market and Kearny by Kirby,
  Petit & Green (concrete and fireproofing, Clinton Fireproofing Co.,
  $85,650), has no page and stays unplaced.)
- **Coverage, 5 August – 30 September 1910** (`dailypacificbuil1910fwdo`,
  issues of 5 August to 30 September, leaves 221–398, every fourth leaf
  but 238, 343 and 394; contracts 2951–3588 as printed): read the same
  way, by six parallel readers, and placed with [`tools/dpb/`](../tools/dpb/README.md)
  at `DPB_YEAR=1910`. **The paper's numbering slips on 8 August:** after
  2987 it prints 2888 and counts on from there, so 2888–2987 are each
  printed twice within a month (once in July or early August, once 8–17
  August). Cite the number as printed and key rows by leaf and number;
  never "correct" the run by adding 100, which collides with the next
  issues' real numbers. One-off misprints the index contradicts (3020 for
  3120, 1342 for 3142, 1374 for 3374, 2431 for 3431) are cited by the
  index's number. Leaf 344 is a second filming of 343. No issue of 16
  August (election day) or 1 September (not on the reel: contracts
  3223–3247 unread). Readers write feet and inches with a dash
  ("157-6"); `parse.py` now reads both forms. Trade contracts filed the
  same day for one building with no main contract (418 Geary, the St.
  Francis Realty Co. hotel by W. H. Weeks; 93 Ninth Street, the Dimond
  Estate Co. hotel by Washington J. Miller; 64 Sixth Street, a lodging
  house by B. R. Christensen) are written as one entry with the total;
  sub-trades after a published main contract, and relistings within three
  weeks, are declined. **The San Francisco Call printed the same
  contracts a day later** and many are already on pages from
  `loc-newspapers`: five were declined as repeats and five kept only for
  the architect the Call left out. 711 rows, 94 facts on 75 pages, 19
  of them seeded, 53 held; one held 1945 permit of this source (17 Child
  Street) was taken up with a page this batch seeded. A held 1919
  Building and Engineering News permit at 1330 Fourth Avenue (a page
  seeded here) was left held: its OCR agrees with the issue index, but
  it was not read against the page image.
- **Verified:** 2026-12-02 (5 August – 30 September 1910: read 711 rows,
  resolved 111, published 94 on 75 pages; every issue's index checked
  against its paragraphs, e.g. 2982, the five-storey Class C building on
  Bush west of Powell by N. W. Sexton with J. S. Ourish Co., $60,000,
  published at 753 Bush, and 2958, a one-storey nickelodeon on Sacramento
  east of Presidio Avenue by Geo. M. Cantrell, at 3290 Sacramento.)
- **Coverage, 4 January – 28 February 1911** (`dailypacificbuil1911fwdo`,
  612 leaves, 4 January – 30 June 1911; issues of 4 January to 28
  February, leaves 8–192, contracts 12–599): each issue is four leaves of
  two-page spreads, the front page first; the San Francisco "Building
  Contracts — San Francisco County" sit on the left page of the next leaf
  (front + 1: 9, 14, 18, 22 … 190), index in the second column and the
  paragraphs after it, and in these two months never ran onto another
  leaf. Ignore the Oakland edition's pages on the same reel. **Numbering
  restarts at 1 in 1911**; the reel opens with the 4 January issue at
  contract 12, so 1–11 are not on it. No 48 was printed. The 26 January
  list (244–260) was not filmed: leaves 86 and 87 are both the Oakland
  front page. 304 is printed twice (3 and 4 February, two contracts);
  508 is printed "(500)" and 309 "(039)", cited by the index's number.
  Correction paragraphs (93–100, the Market and Rose Avenue building,
  whose location the 12 January issue corrects; 169, 177, 216, 380,
  547–549, 563–564) were merged onto the rows they correct. No paper on
  13 February (Lincoln's birthday) or 22 February. Several January rows
  print the year as '10 or '11 wrongly; the month decides it. Read by
  eight parallel readers with [`tools/dpb/`](../tools/dpb/README.md)'s
  brief and placed at `DPB_YEAR=1911`. 571 rows; 86 resolved, of which 24
  were declined as repeats — **both the San Francisco Call's contract
  column and *Building and Industrial News* (whose 1911 volume is
  already published) carry most of the larger contracts** — and 7 kept
  only for an architect credit the page lacked. 62 facts on 53 pages, 11
  of them seeded; 63 held. The H. O. Harrison building trade contracts
  (1200 Van Ness, Macdonald & Applegarth) and the First Presbyterian
  Church contracts (1660 Van Ness, Wm. C. Hays with Frank M. Garden &
  Co.) are one entry each.
- **Verified:** 2026-12-03 (4 January – 28 February 1911: read 571 rows,
  resolved 86, published 62 on 53 pages; every issue's index checked
  against its paragraphs by the readers; 376–379, the First Presbyterian
  Church at Sacramento and Van Ness, and 439–441 re-read against the page
  image after publishing and agreed on location, work, names and cost;
  `corner.py --retest` 67 of 67 ok.)
- **Coverage, 1 March – 1 May 1911** (`dailypacificbuil1911fwdo`, leaves
  193–400, contracts 600–1555): the San Francisco front page and its
  contracts leaf (front + 1) alternate with the Oakland edition's front
  page and text leaf, so the San Francisco lists sit four leaves apart
  (194, 198 … in March; the parity shifts, e.g. 246, 250 … then 275, 279 …
  and 327, 331 …: find the masthead). The 21 March issue is not on the
  reel (leaf 261 is an "Issue lacking" card), so 879–898 are missing; 949
  was never printed; 945 is printed twice on 23 March. Long lists run onto
  the right-hand page. Read by eight parallel readers with the brief and
  placed at `DPB_YEAR=1911`: 957 lines (935 contracts after corrections
  merged); 139 resolved, 28 declined as repeats of the Call's contract
  column or *Building and Industrial News*, 3 kept only for the architect
  credit the page lacked; 111 facts on 94 pages, 24 seeded; 96 held.
  The Builders' Realty Co. building at 340 Eddy (trade contracts of 31
  March) and the Rousseau apartments at 955 Pine (4 March) are one entry
  each.
- **Verified:** 2026-12-05 (1 March – 1 May 1911: every issue's index
  checked against its paragraphs by the readers; `corner.py --retest` 119
  of 120 ok, the one disagreement, 1239 on Leavenworth south of
  Francisco, retracted and its page not seeded.)
- **Coverage, 2 May – 30 June 1911** (`dailypacificbuil1911fwdo`, leaves
  401–604, contracts 1556–2501, the end of the reel; 605–611 are a burnt
  Oakland page and end cards). From about leaf 430 the leaves are single
  pages, not spreads, and a list may continue in columns 4–6 under the
  advertisements. No issue is missing. 1977 is printed twice (27 and 29
  May, two contracts); paragraph numbers misprinted 1612, 1800, 2202 and
  2310 are cited by the index's 1613, 1880, 2003 and 2309. Unnumbered
  "Additional contracts" notes were left for their numbered reprints the
  next day (those of 29 June fall in the 1 July issue, not on the reel).
  947 contracts after corrections merged; 168 resolved, 44 declined as
  repeats of the Call's contract column or *Building and Industrial
  News*, 9 kept only for the architect credit the page lacked; 124 facts
  on 102 pages, 19 seeded; 75 held. The Native Sons' hall at 414 Mason,
  the nickelodeon at 1660 Haight and the apartments at 1254 Taylor each
  carry a day's trade contracts as one entry.
- **Verified:** 2026-12-05 (2 May – 30 June 1911: every issue's index
  checked against its paragraphs by the readers; `corner.py --retest` 144
  of 144 ok.)
- **Coverage, 2 January – 1 March 1912** (`dailypacificbuil1912fwdo`,
  leaves 10–207, 50 issues). Contracts 4886–4890 (2 January, the last of
  the 1911 count), then 1–788: the count restarts with the year. 109, 164
  and 695 are printed twice. From 1912 the locations put the side first
  ("E Folsom 225 N Ripley", "SE Nineteenth and Noe E 105xS 57", "No. 3249
  Folsom"); `parse.py` rewrites those to the street-first forms, without
  which three in five rows went unparsed. 797 contracts after corrections
  merged; 144 resolved, 21 declined as repeats, 4 kept only for the
  architect credit; 123 facts on 92 pages, 24 seeded; 65 held. The German
  House at 601 Polk (contracts 233–243) and the Native Sons' building at 414 Mason
  (664–671) carry a day's trade contracts each. Contract 285, a garage at
  Fourth and Harrison, sits on retired parcel 3762112, now part of the
  vacant 401–425 4th Street.
- **Verified:** 2026-12-05 (2 January – 1 March 1912: every issue's index
  checked against its paragraphs by the readers; `corner.py --retest` 114
  of 114 ok.)
- **Coverage, 2 March – 1 May 1912** (`dailypacificbuil1912fwdo`, leaves
  210–415, 52 issues). Contracts 789–1771, none missing, no issue lacking.
  Every leaf here is a single page; lists run on into columns under the
  advertisements. Paragraphs misnumbered (1363) and (12255) are cited as
  the index's 1364 and 1255. `parse.py` now also turns diagonal
  side-first lines ("SE Market 325 SW 6th") round and reads Berlin Street
  as today's Brussels Street. 983 contracts after corrections merged; 144
  resolved, 24 declined as repeats, 5 kept only for the architect credit;
  120 facts on 103 pages, 24 seeded; 78 held.
- **Verified:** 2026-12-05 (2 March – 1 May 1912: every issue's index
  checked against its paragraphs by the readers; `corner.py --retest` 123
  of 123 ok.)
- **Coverage, 2 May – 29 June 1912** (`dailypacificbuil1912fwdo`, leaves
  418–615, 49 issues, to the end of the reel; 616–619 are end cards and
  targets). Contracts 1772–2775, none missing. The 30 May issue is
  lacking but the count runs on unbroken; no paper on 14 May (election
  day). The 29 May issue is filmed again at leaf 610, out of order, and
  was read once. From about leaf 520 the San Francisco fronts fall on odd
  leaves. 1804 and 2669 are each printed for two contracts; 1779 was
  cancelled and is left out. 1,004 contracts after corrections merged;
  159 resolved, 33 declined as repeats, 7 kept only for the architect
  credit; 126 facts on 97 pages, 21 seeded; 65 held. A held Richmond
  Review fact at 617 Clement was published with the stores built there.
- **Verified:** 2026-12-05 (2 May – 29 June 1912: every issue's index
  checked against its paragraphs by the readers; `corner.py --retest` 127
  of 127 ok.)
- **Coverage, 1 July – 28 August 1912** (`dailypacificbui71912fwdo`, the
  July–December reel; leaves 0–6 are blank, targets and title cards;
  issues on leaves 9–209, 50 issues). Contracts 2776–3619, none missing;
  no paper on 4 July. The 3 July Oakland front and the 24 August San
  Francisco front are filmed twice, which shifts the parity of the fronts.
  3430 was released two days after it was recorded and is left out. 843
  contracts after corrections merged; 107 resolved, 20 declined as
  repeats, 2 kept only for the architect credit; 87 facts on 74 pages, 23
  seeded; 70 held. 2853 Golden Gate, now a condominium, is paged as the
  building with its units.
- **Verified:** 2026-12-05 (1 July – 28 August 1912: every issue's index
  checked against its paragraphs by the readers; `corner.py --retest` 88
  of 88 ok.)
- **Coverage, 29 August – 1 November 1912** (`dailypacificbui71912fwdo`,
  leaves 212–417, about 49 issues). Contracts 3620–4540, none missing; no
  paper on 2–3 September, 9 September or 12 October. Unnumbered
  cancellation and release notices match no numbered contract. 921
  contracts after corrections merged; 135 resolved, 23 declined as
  repeats, 5 kept only for the architect credit; 112 facts on 97 pages,
  26 seeded; 61 held.
- **Verified:** 2026-12-05 (29 August – 1 November 1912: every issue's
  index checked against its paragraphs by the readers; `corner.py
  --retest` 104 of 105 ok, 1 untested.)
- **Coverage, 2 November – 31 December 1912** (`dailypacificbui71912fwdo`,
  leaves 418–614, end of reel; end cards 615–619). Contracts 4541–5286,
  none missing; no paper on 5 November, 28 November or 25 December. 746
  contracts after corrections merged; 87 resolved, 25 declined as repeats,
  4 kept only for the architect credit; 66 facts on 56 pages, 11 seeded;
  46 held. Every Daily Pacific Builder reel on the Internet Archive is
  now read.
- **Verified:** 2026-12-05 (2 November – 31 December 1912: every issue's
  index checked against its paragraphs by the readers; `corner.py
  --retest` 73 of 73 ok.)
- **Verified:** 2026-12-22 (held take-up: the 1908 contract for a three-storey frame dwelling at NW California and Sixth Avenue published on 189 6th Avenue, roll 1908 and three storeys; the 1912 contract at N Jackson 66 E Battery kept back on 220 Jackson, where the roll's four storeys of 1913 and a record with no lot size leave the building in doubt.)
