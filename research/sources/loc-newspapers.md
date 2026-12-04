# loc-newspapers — Historic newspapers, Chronicling America (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id `loc-newspapers`.
>
> - **Kind:** newspaper OCR corpus · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** high — see the register for what that rates.
> - **Verified:** 2026-11-28 (the *Call*'s 1898 Builders' Contracts list,
  from `ahwahnee_ver01`'s OCR: found by its heading and split on "(owner)",
  271 entries on 129 pages read by hand into
  `sn85066387-1898-building-contracts.json`; 207 findings, 64 entries left
  out as sub-contracts, repeats or cut locations. Placed with the pre-1909 lot
  engine (`/mnt/project-files/pre1909/`, scripts in
  `/mnt/project-files/call-1898/`): 11 published on 11 pages, among them the
  Wells Fargo Building at 71 Second (placed by name, it survived 1906), 2518
  Jackson (Salfield & Kohlberg) and 2518 Pacific (Frank S. Van Trees); 1
  declined, 20 held for a page, 175 unresolved, mostly because the one parcel
  the lot covers has a building the roll dates after 1900. Learned: the
  pre-fire list prints the owner first and the lot after the cross street,
  the same shape `norm.py` reads; hand-reading 271 entries took less time
  than fixing an auto-parser for the OCR's street names. 1900-05 is next on
  the same route.)
> - **Verified:** 2026-11-28 (the *Call*'s 1897 Builders' Contracts list,
  from `fredsplace_ver01` and `idyllwild_ver01`: the list starts only in
  mid-August 1897 and runs a few entries a day; 31 entries, 20 findings in
  `sn85066387-1897-building-contracts.json`, 1 published (4417 18th Street),
  19 unresolved.)
> - **Verified:** 2026-11-28 (the *Call*'s Builders' Contracts for January
  and December 1903 and for 1904 as far as `darwin` holds it (February-April,
  June-December): 50 and 272 entries read by hand into
  `sn85066387-1903-building-contracts.json` (30 findings, 1 published, the
  Fairmont's steel erection declined as a second contract, 3 held) and
  `sn85066387-1904-building-contracts.json` (159 findings, 11 published, 29
  held; 6 left unresolved where the roll's storeys disagree or the lot
  burned).)
> - **Verified:** 2026-11-28 (the *Morning Call*'s (`sn94052989`) Builders'
  Contracts list, found in the `kaweah` batch: the column runs 1890-1894 under
  the same heading, but before mid-1894 it prints only the lot, no building.
  1894 (May-November) read by hand: 81 entries in
  `sn94052989-1894-building-contracts.json`, 8 published, among them the
  Whittier house's main contract (2090 Jackson, O. E. Brady, $45,036), the
  Gibbs house's carpentry (2622 Jackson) and St. Mark's Lutheran Church's
  (1111 O'Farrell); 3 held. Most entries give an offset with no lot size and
  stay unresolved. Scripts: `/mnt/project-files/call-1898/mc/` (`mcblocks.py`
  cuts the blocks, `H94m.py` the readings, `mkentries.py` the entries file;
  `place2.py` and `mkfind.py` run with `Y=1894m`). Text extracted to
  `txt/sn94052989/`. Then `hemet` (May-June 1891, January and September
  1892, July 1893-May 1894): 108 entries with a measured lot or a named
  building read into `sn94052989-1893-building-contracts.json`, 12
  published, among them two 1893 city buildings (1152 Oak by R. Doyle & Son,
  3022 Washington by W. S. Wickersham), Trinity Episcopal Church's fittings
  (1668 Bush) and St. Mark's brick church contract (1111 O'Farrell, by
  name); 14 held. A run-in entry's raw span is cut at its amount; check every
  span for the next owner's name before publishing. Then `garberville`
  (May 1892-March 1895, with gaps) and `oakland` (June 1890-August 1891): 96
  blocks, 29 entries read into `sn94052989-1892-building-contracts.json`, 7
  published: two fitting contracts for the Hibernia Bank (1 Jones, 1891-92,
  by name, the bank having survived the fire), the Edward Coleman house's
  concrete work (1701 Franklin, 1895), Trinity Presbyterian Church's
  millwork (3261 23rd, 1891, let by the Howard Street Presbyterian Church),
  the French Hospital's boilers (4131 Geary, 1894, site history), 351
  Divisadero (1890) and 727 Capp (1894); 5 held. A `CUT` dict in the H file
  trims a span that runs into the next owner. Sunset lettered streets are H
  Lincoln Way, I Irving, J Judah, M Moraga, O Ortega: the Call's 1897-1904
  readings had shifted fifteen of them one letter, corrected before any was
  published.)
> - **Verified:** 2026-11-28 (the *Call*'s 1895-96 list, batch `dogtown`
  (March 1895-April 1896): printed in the Morning Call's form, "Owner with
  Contractor, to build on …", with no "(owner)" marker, so `extract.py`
  finds nothing; cut with `mc/mcblocks85.py`, read into `H95.py`, entries by
  `mc/mkentries85.py 1895`. 256 blocks, 18 entries taken into
  `sn85066387-1895-building-contracts.json`, 2 published: the Richard E.
  Queen house's main contract (2212 Sacramento, Mahoney Bros., $27,095,
  June 1895) and a cottage at 57 Noe; 1 held. `dogtown` ends in April 1896.)
> - **Verified:** 2026-11-29 (the *Call*'s May-December 1896 list, batches
  `carlsbad` and `joshuaTree`, same form: 110 blocks, nearly every entry an
  offset with no lot size. 2 taken into
  `sn85066387-1896-building-contracts.json`, both published: William B.
  Bourn's interior work on the Bourn Mansion (2550 Webster, $12,000,
  December 1896, by name) and 1083 York. The Call's list is now read from
  March 1895 to August 1905 as far as the batches hold it; January-July 1897
  prints no list.)
> - **Verified:** 2026-11-29 (the *Call*'s 1895-1905 building news outside
  the Builders' Contracts lists, from the OCR already on disk: a scripted
  search for an architect within 500 characters of a corner, side or offset
  found 524 passages, 201 after dropping notices to bidders, out-of-town news
  and repeats. About two thirds are contract-list entries the 1895-1905
  batches already read, and most of the rest are downtown buildings the 1906
  fire took. 13 findings in `sn85066387-1895-1905-building-news.json`: 4
  published — Shea & Shea's plans for Holy Cross church (1820 Eddy, 1897)
  and St. Paul's (1660 Church, 1900), the Hahnemann hospital contract
  (3698 California, 1905, Meyers & Ward), and Eugene de Sabla's purchase of
  Frederick Meyer's house at 1916 Octavia (1902); 9 unresolved, among them
  Reid Brothers' William G. Irwin house and William Mooser's Broadway lot.)
> - **Verified:** 2026-11-29 (the *Call*'s 1907-08 building news outside
  the Building Contracts lists, April 1907 to December 1908 from `indio` and
  `llano`; June 1907 and July 1908 are not in the batches. A scripted search
  for an architect within 500 characters of a corner, side or offset found 54
  passages; about half are Oakland, Berkeley or name no building. 12 findings
  in `sn85066387-1907-1908-real-estate.json`: 5 published by name or lot —
  the Grant Building leased to the courts (1095 Market), the Columbia
  Theater (333 Mason), Rousseau's Chinese hotel (819 Sacramento), Albert
  Pissis buying 2800 Pacific, and the Transcontinental Freight warehouse
  (625 3rd); 7 unresolved. These years have no real-estate page as dense
  as 1909's, so news that names no architect was not searched.)
> - **Verified:** 2026-11-29 (the *Call*'s 1909 Saturday real-estate pages,
  between the 1906 page and the 1910 section: 74 OCR pages, found by their
  headings; 615 candidate passages scanned and about 90 read against the
  page. 39 findings in `sn85066387-1909-real-estate.json`: 24 published on
  24 pages by corner, offset or name with `corner.py` — among them the
  Emerson Building (135 Powell, Albert Pissis, for the minstrel Billy
  Emerson's widow), the Gallatin Building leased to Newbegin's, the
  Heineman "toothpick" on Bush, the Fredericks building on the Pacific Union
  Club's old site (D. H. Burnham & Co.), Charles M. Plum & Co. opening in the
  Nuttall Building, the Wieland Building (Tosca's, 240 Columbus), the Hammam
  baths, the Home Telephone exchanges on Grant and at 17th and Albion, the
  Denman School's plans and the city hospital's Tharp-Rixford group, and
  G. W. Kelham's share in the earlier Bohemian Club clubhouse (site history); 4 held; 11
  unresolved. The block-face entries with an architect but no offset are
  left for a later `corner.py` batch.)
> - **Verified:** 2026-11-28 (the *Call*'s 1905 Builders' Contracts as far
  as `felix`, `plasse` and `oasis` hold them (January-June, August): 391
  entries read by hand into `sn85066387-1905-building-contracts.json` (227
  findings, 26 published, 39 held, 2 declined where the page credits another
  architect or builder: the Century Club's January 1905 contract names
  Schulze & Brown, the page Julia Morgan). 16 left unresolved where the
  roll's storeys disagree, 4 where the lot burned. Learned: a run-in second
  contract under another owner's entry is numbered 1000 above its entry
  (`H05.py`); a Julia Morgan dwelling at Washington and Cherry (3899
  Washington, parcel 0992030) is held for a page. July and September-December
  1905 are in no batch on disk. September 1903 (`felix`, 29 entries) was
  read the same day and appended to the 1903 file as entries 50-78: 3 more
  published, the Hotel Drisco's 1903 main contract on 2901 Pacific, the
  Flood Building's cabinets on 870 Market by name, and St. Anne's Home's
  laundry as site history on 300 Lake.)
> - **Verified:** 2026-11-28 (the *Call*'s 1902 Builders' Contracts list,
  January-October, the months `carmel`, `darwin` and `quincy` hold: 220
  entries read by hand into `sn85066387-1902-building-contracts.json`; 107
  findings. 5 published: 866 Capp, 1588 Union, 930 Hayes (the Alamo
  apartments), Clara Hellman Heller's Krafft house at 2020 Jackson, and, by
  name, the October 1902 clearing of the Fair lot for the Fairmont Hotel
  (Reid Bros.). 14 held, 88 unresolved. Downtown most of the year's big jobs
  (the St. Francis, the Mutual Savings Bank) are in the burned district.)
> - **Verified:** 2026-11-28 (the *Call*'s 1901 Builders' Contracts list,
  January-July from `brea_ver01`, August-December from `carmel_ver01`,
  `darwin_ver01` and `quincy_ver01`: 355 entries read by hand into
  `sn85066387-1901-building-contracts.json`; 215 findings. 13 published,
  among them Most Holy Redeemer Church (110 Diamond, Devlin's frame church),
  and three whose pages already credited the architect the entry names
  (1964 Pacific, Havens; 1345 McAllister and 2250 Vallejo, Dunn). 24 held,
  178 unresolved. A three-story building for William Keith by Willis Polk
  on Washington west of Lyon lands on a third of the Swedenborgian Church's
  parcel and is left unresolved. The batches also hold January-October 1902
  and most of 1904, extracted to `txt/`; `darwin` is kept in `tar/`.)
> - **Verified:** 2026-11-28 (the *Call*'s 1900 Builders' Contracts list,
  from `albion_ver01` and `brea_ver01`: 335 entries read by hand into
  `sn85066387-1900-building-contracts.json`; 173 findings, the rest
  sub-contracts, repeats or cut locations. 9 published: seven on a roll year
  of 1900-02 (174 19th Avenue, 3460 Clay, 2828 Folsom, 190 Hermann, 1031
  Stanyan, 3020 Pacific, 919 South Van Ness, printed "Howard street") and two
  placed by name: Alvinza Hayward's eleven-story steel frame on the Kohl
  Building, 400 Montgomery, and Fanny Stevenson's Willis Polk house at Hyde
  and Lombard, seeded as 2319 Hyde with a second fact from the Russian Hill
  Neighbors' tour notes (it survived 1906). 11 held, 153 unresolved, 1 left
  unresolved as pre-fire in the burned district (1736 Larkin). James L.
  Flood's 1900 house on Broadway is not 2222 Broadway, his 1912-13 mansion.)
> - **Verified:** 2026-11-28 (the *Call*'s 1899 Builders' Contracts list,
  from `exeter_ver01`, `joshuaTree_ver01` and `carlsbad_ver01`: 359 entries
  on 138 pages read by hand into `sn85066387-1899-building-contracts.json`;
  241 findings, 118 left out as sub-contracts, repeats (27 May reprints the
  week's list) or cut locations. 6 published: 2366 Broadway, 92 Henry, 137
  Noe, and three placed by name, the Spreckels Temple of Music (Giletti's
  concrete contract of 23 June 1899), the church of St. Francis of Assisi
  (Devlin's 1899 cementing of the brick walls) and the Montgomery Block as
  site history on 600 Montgomery; 2 declined (900 22nd Street, whose page
  credits another builder), 20 held, 213 unresolved. The William G. Irwin
  and John D. Spreckels houses of 1899 (Reid Bros.) stood where the roll now
  dates buildings of 1961 and 1928, so they stay unresolved.)
> - **Verified:** 2026-11-19 (the rest of the re-test chain in one pass:
  the 1910 `offsets` file and the 1911, 1912 and 1913 real-estate and
  building-contract batches, whose 456 corner.py placements carried no corner
  fields. 402 filled by parsing `address_as_written` ("S line of Pine street,
  137:6 E of Jones street, 94:6x137:6"), 54 by hand from `raw.text`, keeping
  out any side, offset or direction the OCR garbles. The 1913 January–July
  batch's 44 corners wrote their quadrant as `corner`, so earlier re-tests ran
  only the reach test on them; `--retest` now reads that field. Across 572
  placements: **13 disagreeing**; flipping every side and quadrant made 396 of
  the 1911–1913 contract placements disagree, so the test discriminates. 2
  kept: the Ellsworth apartments (1580 Jackson, whose offset conflict the page
  already states) and the Meyer & Liebes building at the Market–Sutter–Sansome
  gore, placed by name. **2 re-placed:** Klenck & Muller's 1912 flat-and-store
  contract from 2200 Clement to **2250 Clement**, the NE corner of 24th Avenue
  (page seeded), and Christiansen & Smith's 1912 contract from 1159 Clay to
  **1055 Mason / 1101 Clay**, the SW corner of Clay and Mason. The second is
  the record's 49:6 by 58 to the square foot. **9 retracted** (8 off 8 pages,
  1 already declined), among them 1109 Montgomery, whose record prints
  "Montgomery avenue", Columbus Avenue's name until 1909. Four of the 13 (260
  Mission, 2200 Clement, 1159 Clay, 5515 California) were the lot-area trap:
  a lot on the same block with the corner lot's area, one to three lots away.
  Also corrected: all 16 `address_as_written` values in the `offsets` file had
  the record's side word in place of its direction ("Bush street, 137 feet
  north of Sansome" for "north line of Bush street, 137 feet east of
  Sansome"). Re-run: every placement in the seven files ok or untested, bar
  the two kept. **Not yet done:** the 1907–1913 lists' refused single
  candidates, and the `corner_quad`-less hand placements in any later batch.)
> - **Verified:** 2026-11-14 (the no-lot-size rows whose parcel had no page:
  132 parcels drafted from `manifests/loc-newspapers-lot-geometry.json`, 141
  contracts read by a second reader against each draft's roll and permits.
  **45 published on 41 pages, 39 of them new**; 96 held, most because the
  roll year sits outside the contract's window, the storeys differ, or the
  building was replaced, and their 93 drafts deleted. Not yet done: 42
  parcels of this grade with no address row in EAS, strict-grade rows on
  condominium parcels with no page (84), and the entries the OCR cannot
  place.)
> - **Verified:** 2026-11-13 (records that print no usable lot size but whose
  starting line is a lot line today, a grade that named the same parcel as
  222 of 222 earlier hand placements. The 134 on existing pages were each
  read by a second reader: **80 published on 62 pages** (55 as facts about
  the standing building, 25 as `site history`), 54 held. Bare named corners
  agreed only 60 times in 69 and stay unplaced. Not yet done: the 185 rows
  of this grade whose parcel has no page.)
> - **Verified:** 2026-11-13 (the strict-grade rows on single-lot parcels with
  no page: 178 parcels drafted from `manifests/loc-newspapers-lot-geometry.json`,
  196 contracts read by a second reader against the roll and each draft's
  permits. **135 published on 119 pages, 118 of them new**; 61 held, mostly
  where the storeys contradict or only a bucket year dates the building, and
  their drafts deleted. Not yet done: strict-grade rows on condominium
  parcels with no page (84), records with no lot size whose starting line is
  a lot line today (319), and the entries the OCR cannot place.)
> - **Verified:** 2026-11-12 (the unresolved entries re-placed by lot
  geometry instead of roll year. Of 10,495 unresolved, 5,374 give a
  measurable line or corner; the record's lot drawn on the parcel shapes
  from the block corner puts 1,016 on one unchanged lot, 759 inside a larger
  parcel and 1,090 at a point with no lot printed. The strictest grade, lot
  lines within 2 ft of today's, is 784 rows; the 283 of them on existing
  pages were each read by a second reader against the print and the page:
  **168 published on 138 pages** (140 as facts about the standing building,
  28 as `site history` on a later building's page), 115 held, almost all
  because the roll year alone cannot say whether the building is the same
  one. No page seeded. Not yet done: the 501 strict-grade rows whose parcel
  has no page, the weaker grades, and about 4,100 entries missing a side,
  offset or street in the OCR. See LESSONS.md, 2026-11-12.)
> - **Verified:** 2026-11-10 (the 1910 permits batch,
  `sn85066387-1910-permits.json`, re-tested with `corner.py --retest`. Its 42
  placements carried no corner fields ("42 no fields"); all 42 filled from
  the record and re-tested: **39 ok, 2 disagreeing, 1 untested**; flipping
  every quadrant and side made all 41 directional entries disagree. Both
  disagreements confirmed on a re-read: **0118** moved from 523 Madrid to
  **472 Madrid** (page seeded) — the record's NW line NE of Persia, where the
  placement had the SE line SW of it; **0141** retracted off 4117 18th, a lot
  three in from the Collingwood corner the record names, with no corner lot
  of the period to take its place. The untested entry, 0166 on 8th Avenue,
  prints no side; `--retest` now checks the offset of such a record, and it
  passes. Re-run: 41 placements, 41 ok. The batch now has 47 resolved and
  44 published, from 48 and 45. 1 fact off 1 page, 1 moved.)
> - **Verified:** 2026-11-09 (the 1910 July–December real-estate batch
  re-tested, and the two 1908 placements the last line named re-read. h2's 39
  corner.py placements carried no corner fields (`--retest`: "39 no fields");
  all 39 were given `street_name`, `extra.cross_street_name` and the
  record's `corner_quad` or `side` (plus `offset_ft`, `direction`, `lot_ft`
  where printed) and re-tested: **35 ok, 4 disagreeing**; flipping every
  quadrant and side made all 34 directional entries disagree. 2 kept — the Call
  Building (0405, 125 ft from the Market–Third–Kearny–Geary node) and the
  Savings Union (0444, 135 ft from the Market–Grant–O'Farrell node), both
  placed by name with Planning naming the parcel; 2 retracted — **0013** off
  1023 Market (frontage 212–239 ft from the Sixth Street node against a lot
  printed 250 ft out; its 2,250 sq ft "match" was the record's 25 by 90 L in
  Stevenson Street, not the Market lot) and **0415** off 401 O'Farrell (the
  SW corner, not the NE the loan names; the page's NRHP record dates its hotel
  to 1909, a year before the loan). The 1908 pair, measured with the new
  `corner.py A B --along DIR`: **1285** off 651 5th Avenue (its parcel fronts
  70 ft past the printed lot; the lot at 230 ft is 639 5th Avenue, 5 ft off)
  and **1540** off 243 7th Avenue (20 ft past; the lot at 232:6 is 241 7th
  Avenue, rolled 1911) — neither re-placed. 4 published facts off 4 pages. The
  h2 batch now has 131 resolved and 128 published; the re-test re-run gives 37
  placements, 35 ok, 2 the kept by-name entries. 2 of 39 retracted,
  against 0 of 41 for January–June.)
> - **Verified:** 2026-11-08 (a second pass over the same 1910
  January–June real-estate batch, run before the 2026-11-07 pass merged;
  merged onto it. `--retest` gained an **offset check** (a line entry's
  parcel frontage must overlap the printed lot, allowing half a cross
  street's width) and a **reach check** for two-street records with no
  quadrant. On this batch: every offset entry's frontage begins 22-39 ft past
  the printed offset; 5 of the 6 by-name placements given their two streets,
  4 within 100 ft, and 0081, the Savings Union on 1 Grant, 135 ft from the one
  DPW node of Market, Grant and O'Farrell — kept, Planning names the parcel
  the Savings Union branch, roll 1910. Nothing off a page. Swept over the
  1907–1910 contract batches: Market "75 / 275 ft SW of Third" flags (711,
  735) are the Market–Third–Kearny–Geary node, which sits about 100 ft off
  Third's line — 701's exact 75 ft Claus Spreckels lot puts 711 where printed
  — and **two 1908 placements to re-read: 651 5th Avenue ("W line, 230 S of
  Balboa") and 243 7th Avenue ("W line, 232:6 S of California")**, frontages
  110 and 95 ft past the printed offset, whose `resolution.apn` (1639059,
  1426061) is not the parcel their method names (1639012, 1426009).)
> - **Verified:** 2026-11-07 (the 1910 January–June real-estate batch
  re-tested with `corner.py --retest`: its 41 corner.py placements were hand
  placements that kept the corner only in `address_as_written`, so the first
  run printed "41 untested" — a pass on nothing. 35 were given the record's
  `street_name`, `cross_street_name`, and `corner_quad` or `side` (plus
  `offset_ft` and `direction` where printed) and re-tested: **35 ok, 0
  disagreeing**; flipping every quadrant and side made all 35 disagree, so the
  test discriminates. 6 have no quadrant to test — the Union Trust and Savings
  Union at the Grant–Market–O'Farrell gore, the Head Building at Post and
  Grant, the Mission Savings Bank at 16th and Valencia, the First Baptist
  Church at the Waller–Octavia junction and the Turn Verein's "site of the old
  one" — all placed by name or by a lot area to the square foot. No page
  changed; the batch stays at 76 resolved and 73 published. `--retest` now
  counts such entries as `no fields` and says so.)
> - **Verified:** 2026-11-02 (the *Call* of Sunday 25 March 1906, the only
  issue of January–March 1906 on the bulk route, from `curiv_jenner_ver01`
  reel `00100480748`: 56 OCR pages scanned, 337 numbered-address mentions, no
  Building Contracts list (it ran Monday to Saturday). The p. 54 real-estate
  column, "Big Realty Deals Mark Busy Week", read whole: 77 items, 26
  findings. 2 resolved and published, on 2301 Folsom (store and four flats,
  SE corner of 19th) and 957 Hayes (an apartment house, 206 ft west of
  Fillmore; page seeded). 24 unresolved, 15 of them pre-fire in the district
  that burned three weeks later. Batch file
  `findings/loc-newspapers/sn85066387-1906-03-25-real-estate.json`.)
> - **Verified:** 2026-11-06 (the 1910 Building Contracts batch re-tested:
  207 corner.py placements checked with `corner.py --retest` — 187 ok, 11
  untested, 9 disagreeing; each re-read against the parcels at the corner,
  their quadrant against the DPW node and their outlines measured. 6
  retracted (5 published, now off 5 pages; 1 declined, whose published twin
  in the permits batch is retracted with it and off 2280 Mission); 2
  re-placed — the Keystone apartments' painting contract to 1369 Hyde, the
  building the record names, and E. C. Deiselkamp's brick dwelling to 2759
  Broderick, the SW corner lot of Union, seeded; 1 kept (the Olympic Club,
  placed by name on a 307 ft holding). 4% of placements, between 1909's 3%
  and 1907's 5%. The batch now has 210 resolved and 163 published; the
  re-test re-run gives 201 placements, 189 ok, 11 untested, 1 the kept
  Olympic Club.)
> - **Verified:** 2026-11-05 (the 1909 Building Contracts batch re-tested:
  230 corner.py placements checked with `corner.py --retest` — 218 ok, 4
  untested, 8 disagreeing; each re-read against the parcels at the corner and
  their quadrant against the DPW node. 7 retracted (6 published, now off 6
  pages; 1 already declined as a further contract); 1 re-placed — George
  Hudson's 1909 three-storey contract at the NW corner of 17th and Guerrero,
  moved from 500 Guerrero (the SW corner) to 494 Guerrero, the NW corner's one
  parcel, roll 1909, three storeys. None stand. The lowest rate of the three
  batches re-tested (3% against 1908's 7% and 1907's 5%). The batch now has
  277 resolved and 223 published on 222 pages; the re-test re-run gives 223
  placements, 219 ok, 4 untested.)
> - **Verified:** 2026-11-04 (the 1907 Building Contracts batch re-tested:
  274 corner.py placements checked with `corner.py --retest` — 255 ok, 1
  untested, 18 disagreeing; each re-read against the parcels at the corner
  (`corner.py A B --year 1907`) and the parcel centroids against the DPW node.
  11 retracted (9 published, now off 9 pages; 2 already declined); 3 re-placed
  on the parcel that holds the corner the record names — 1301 Leavenworth
  (exact 57:6 by 82:6 lot) and 749 Grant, both seeded, and the Italian-American
  Bank's fixtures contract moved from the Potter Building to 456 Montgomery,
  where three more named bank entries now resolve as further contracts; 4 stand.
  Three of the four were false alarms from `network_corner`'s axis, which took
  a street's bearing from a 27–62 ft kerb-return arc (Market at 7th, Broadway at
  Mason); fixed in `corner.py`, and the 1906 and 1908 re-tests re-run with no
  change. The batch now has 290 resolved and 233 published on 233 pages.)
> - **Verified:** 2026-11-03 (the 1908 Building Contracts batch re-tested:
  441 corner.py placements checked with the new `corner.py --retest` against
  the DPW street centrelines — 395 ok, 12 untested, 34 disagreeing; each
  disagreement re-read against the parcels at the corner; 30 retracted, 25 of
  them published, now off 25 pages; 4 kept (the Spreckels Building, 701
  Market). Calibrated on the 1906 batch, which was placed with the centreline
  test: 163 ok, 1 disagreeing, the Italian American Bank, placed by name.
  Also closed the two checks this line used to name: 1499 Sutter stands, and
  the Union Trust building is demolished, at 2–8 Montgomery's corner.)
> - **Verified:** 2026-10-05 (the *Call*'s daily Building Contracts lists for
  16 December 1912 – 15 July 1913, from `curiv_elderwood_ver02`: 5,877 OCR
  pages scanned, 480 page-blocks on 168 days — 310 located by heading and
  shape, 170 by a sweep of the real-estate pages — 754 contract entries read,
  1,017 candidate paragraphs rejected, 23 reprints folded in, 731 findings (668
  building contracts, 63 alterations). 120 resolved on 120 parcels: 116 by lot,
  offset and corner with `corner.py --batch --json` and its new centreline
  test, 4 on a printed number checked against the roll. 611 unresolved. 91
  published on 91 pages, 49 of them seeded. 29 declined: 27 further contracts
  for a building already carrying one, 2 contradicting what the page already
  records. Batch file
  `findings/loc-newspapers/sn85066387-1913-jan-jul-building-contracts.json`.)
> - **Verified:** 2026-10-05 (the *Call*'s daily Building Contracts lists for
  1 April – 31 December 1906, from `curiv_hercules_ver01`: 5,188 OCR pages
  scanned, 159 page-blocks on 145 days, 1,373 candidate segments read, 141 of
  them not entries, 1,232 contract entries and 27 run-on entries inside them,
  1,259 findings (1,193 building contracts, 66 alterations). 191 resolved on
  154 parcels: 158 by lot, offset and corner with `corner.py --batch --json`
  and a centreline side test, 33 on a building the record names or a number
  checked by hand. 1,068 unresolved. 145 published on 145 pages, 60 of them
  seeded. 46 declined: 37 further contracts for a building already carrying
  one, 9 contradicting what the page already records. Batch file
  `findings/loc-newspapers/sn85066387-1906-building-contracts.json`.)
- **Coverage:** 10 batches / 58,620 pages scanned for address mentions in August 2026 (no findings file; see below), and the *Call*'s Real Estate and Financial Section read in full for 1911 and 1912, as held for 1913, and for the whole of 1910 (January–June and July–December batches, then re-read for its owner-only permits, contracts, loans and building sales in `sn85066387-1910-permits.json`), into `findings/loc-newspapers/sn85066387-<year>-real-estate.json`. The daily Building Contracts lists of 1911 and 1912 are read in full into `sn85066387-1911-building-contracts.json` and `sn85066387-1912-building-contracts.json`, 1913's into `sn85066387-1913-building-contracts.json` (1–15 February, 16 July–8 December) and `sn85066387-1913-jan-jul-building-contracts.json` (16 December 1912 – 15 July 1913, from `elderwood`), 1910's in full into `sn85066387-1910-building-contracts.json`, and 1909's in full into `sn85066387-1909-building-contracts.json`.
> - **Local corpus:** `research/corpora/loc-newspapers/` — `tar/` for the batch OCR tarballs, `txt/<lccn>/<yyyy>/<mm>/<dd>/ed-1/seq-N/ocr.txt` for the extracted pages. A fresh container has none of it.
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** Full-text OCR of digitized San Francisco dailies from the Library
  of Congress. A local mirror lives in `research/corpora/loc-newspapers/` (not
  committed — see `.gitignore`; older clones hold it at `sources/loc-newspapers/`,
  which still works if it's already there); `state.json` records which batches
  have been pulled.
  Two titles are held so far, and their runs abut exactly, because the first
  was renamed into the second:
  - `sn94052989` — *The Morning Call* (San Francisco). Local coverage: 1890–1894.
  - `sn85066387` — *The San Francisco Call*. Local coverage: 1895–1896,
    1900–1902, 1905–1910.
- **Citation URL:** `https://chroniclingamerica.loc.gov/lccn/<lccn>/<YYYY-MM-DD>/ed-<n>/seq-<n>/`
  — one page image; it redirects to the current `loc.gov` viewer. The OCR file
  path maps to it directly: `sn85066387/1895/04/08-ed-1-seq-004.txt` →
  `.../sn85066387/1895-04-08/ed-1/seq-4/` (drop the leading zeros on `seq`).
- **Citation label:** name the paper, the issue date and the page —
  "*The San Francisco Call*, 8 April 1895, p. 4".

### What is actually usable

Four recurring columns carry address-level facts. Only two of them resolve to
a street number, which is the whole constraint:

- **"Building Contracts" / "Builders' Contracts"** — owner, contractor,
  architect, scope of work and cost. This is a **pre-DBI permit record**, and
  the richest thing in the corpus. But it identifies *new* buildings by
  metes and bounds ("east line of Folsom street, 85 feet south of Twentieth"),
  and only gives a street number for **alterations to an existing building**.
  Those numbered entries are few but excellent.
  It runs **most days**, not weekly, in the Real Estate Transactions column —
  1911 has it in 286 page-blocks — and the metes-and-bounds entries are
  placeable after all: see "The 1911 Building Contracts lists" below.
- **"Real Estate Transactions"** — near-useless as it stands. Entries are
  metes-and-bounds, and the recorded consideration is almost always a nominal
  `$10` or `gift`, not a price. The occasional entry that names a street
  number *and* a real price ("known as 1311 Alabama street, 40x100 feet, sold
  … for $2400") is worth having.
- **"Fire Alarms"** — date, time, alarm box, address, building form
  ("two-story frame") and the damage. Numbered, dated, and directly usable.
- **Classified ads** (to let, for sale, business notices) — the bulk of the
  hits. An ad is dated proof a building **stood at that number**, and often
  states its room count, form (cottage / flat / house) and cross-streets.

### Getting at it (September 2026)

- **The per-page routes are walled; the bulk dump is not.** Every
  `chroniclingamerica.loc.gov/lccn/…/ocr.txt` page, the `loc.gov` JSON search
  and each batch's `BATCH.xml` now answer with a Cloudflare challenge (403, 429,
  or a 308 into `tile.loc.gov` and a 404). The OCR tarballs at
  `https://chroniclingamerica.loc.gov/data/ocr/<batch>.tar.bz2` download whole
  — about 800 MB each, one request — and so do the directory listings under
  `data/batches/<batch>/data/<lccn>/<reel>/`, whose folder names
  (`1911040801`) are the issue dates. One tarball took a 429 and came through
  on a retry ninety seconds later. Extract only the text:
  `tar xjf <batch>.tar.bz2 -C txt --wildcards '*.txt'`.
- **Listing reels in bulk costs the tarballs.** On 2026-10-06 about 900
  directory listings in a few minutes (every reel of every `sn85066387`
  batch) drew a Cloudflare challenge on the whole host, and the tarball route
  then answered 429 with a challenge page — saved under the `.tar.bz2` name,
  5.6 KB — for 45 minutes. The reel *names*, one listing per batch, are
  enough to find a gap: they sort in issue order across batches, so the reel
  numbered next to a gap's neighbour is the one to list. Check a downloaded
  tarball with `file` before extracting.
- **The August 2026 pass left nothing on disk.** Its `state.json` and
  `batch-index.json` went with its container, and it wrote no findings file:
  the 21 pages citing `loc-sf-call-*` ids are what it published, by hand. Its
  "58,620 pages" are the 1890s and 1900s years below, and its mention counts
  cannot be re-derived without re-fetching.
- **The citation URL still works for a reader.** The page URL
  `…/lccn/sn85066387/<date>/ed-1/seq-N/` opens in a browser behind the same
  challenge a person passes without noticing; cite it, fetch the tarball.

### Which batch holds which year

Mapped 2026-09-22 from the batch listings (`BATCH.xml` where it answered).
Issue counts per year; a year split across batches needs all of them.

| title | year | batches (issues) |
|---|---|---|
| *San Francisco Call* `sn85066387` | 1895 | `curiv_dogtown_ver01` (302) |
| | 1896 | `dogtown` (121), `carlsbad_ver01` (215), `joshuaTree_ver01` (30) |
| | 1897 | `fredsplace_ver01` (152), `idyllwild_ver01` (212) |
| | 1898 | `ahwahnee_ver01` (365) |
| | 1899 | `carlsbad` (46), `exeter_ver01` (181), `joshuaTree` (137) |
| | 1900–1905 | `albion_ver01` (from January 1900), `brea_ver01` (from May 1900), `carmel_ver01` (from August 1901), `darwin_ver01` (October 1901, 1903, March–November 1904), `felix_ver01` (September 1903, May, June and August 1905), `plasse_ver01` (January 1905), `quincy_ver01` (November–December 1901, December 1904), `oasis_ver01` (February–March 1905) — reel folders mapped 2026-10-05; **no batch holds January–March 1906** except a single issue, **25 March 1906**, on reel `00100480748` inside `curiv_jenner_ver01` (a 1909–1910 batch; found 2026-10-06 by sorting every batch's reel names, the reel numbered just before `hercules`'s first, `0010048075A`, 1 April 1906); **that issue read 2026-11-02** (`sn85066387-1906-03-25-real-estate.json`) |
| | 1906–1907 | `hercules_ver01` (275 + 92), `indio_ver01` (1907: 245), `mecca_ver01` (1907: 28) — **the daily Building Contracts lists read in full** for 1907 (2026-10-04) and for 1906 as far as `hercules` holds it, 1 April–31 December (2026-10-05) |
| | **1908** | `indio` (90), `jenner_ver01` (31), `llano_ver01` (245) — **fetched 2026-10-04**; **the daily Building Contracts lists read in full** 2026-10-04 |
| | **1909** | `jenner` (92), `llano` (61), `mecca` (151), `needles_ver01` (61) — **all four fetched 2026-10-03**; **the daily Building Contracts lists read in full** 2026-10-03 |
| | **1910** | `curiv_jenner_ver01` (90), `curiv_klamath_ver01` (122), `curiv_mecca_ver01` (122), `curiv_needles_ver01` (31) — **all four fetched 2026-09-23**, again 2026-10-03; **read in full** (January–June, July–December, and twice more for owner-only corner/offset entries with and without a lot, #407 and #412), and **the daily Building Contracts lists read in full** 2026-10-03 |
| | **1911** | `curiv_betteravia_ver02` (Jan–Aug, 5,901 pages), `curiv_angwin_ver02` (Sep–Dec, 2,996 pages) — **both on disk** |
| | **1912** | `angwin` (106), `calipatria_ver03` (183), `dardanelle_ver01` (64) — 9,693 pages, **all three fetched 2026-09-23**; nothing after 15 December in these three — 16–31 December is in `curiv_elderwood_ver02` (see 1913) |
| | 1913 | `dardanelle` (15: 1–15 February), `grimes_ver01` (132: 16 July–8 December) — **both fetched 2026-09-23**; and **`curiv_elderwood_ver02`** (196 issues: 16–31 December 1912 and 1 January–15 July 1913, all but 1–15 February) — **fetched 2026-10-05; the daily Building Contracts lists read in full**. The 2026-09-23 check that called these months "in no batch" missed elderwood, which this table had filed under 1900–1905 unmapped: map a batch by its reel folders before ruling a year out. **9–31 December 1913 is in no batch**: `grimes`'s last reel, `00280768686`, is the highest `sn85066387` reel number in any of the 33 batches that hold the title (checked 2026-10-06) |
| *Morning Call* `sn94052989` | 1890–1895 | `kaweah_ver01`, `hemet_ver01`, `garberville_ver01`, `exeter`, `idyllwild`, `oakland_ver01`, `pescadero_ver01` |

### The 1911 Real Estate and Financial Section

Every Saturday the *Call* ran a one- or two-page **Real Estate and Financial
Section**; its header survives the OCR as `REAL ESTATE AND F…CIAL SECTION`
often enough to find it, and misspelt on three Saturdays out of 51. What it
carries, and what of it is usable:

- **Leases** — the bulk. A broker's column of "For X to Y, the store at N …
  street, five years, $…". Most name only private lessors and lessees, which
  are left out at extraction; what survives is the building's form ("the
  five story and basement brick building"), its name ("the Sachs building"),
  its use (hotel, lodging house, apartment house) or the firm that took it.
- **Sales** — each with the side of the street, the distance from a corner and
  the lot in feet and inches, which is the whole check: "25x137:6" against the
  roll's 3,436 sq ft settled two OCR-damaged numbers.
- **Auction lists** — the building's rooms and form with the lot, a week before
  the sale, and the result the following Saturday.
- **Building news** — new construction with architect and cost, usually by
  corner or "137:6 feet west of Mason" rather than by number. Placed by hand
  with `research/tools/corner.py` on lot area and roll year (see the 1912 and
  1913 notes below).
- **The improvement-club column** — dated meetings at named halls: the Eureka
  Valley Improvement hall at 406 Castro, St. Joseph's hall on Tenth Street,
  the Oakwood Hotel at 1805 Divisadero.
- **Noise** — about half the numbered mentions: advertisers' own office
  addresses, land companies selling British Columbia and the Sacramento Valley,
  and in January and February a savings bank's list of named depositors,
  which is people and never taken.

### The 1906–1913 contracts re-read from page images (2026-12-03 to 2026-12-04)

The unresolved Building Contracts rows whose OCR had lost the location (1,847
rows, 1906–1913) were re-read from Library of Congress page-image crops: 1,723
crops read, 124 rows had no crop. Of the readings, 340 were unusable (no
location printed, or a narrative item), 106 doubtful and so not placed, 38
printed a street number, and about 1,240 gave a measurable location. Placed
with the pre-1909 lot engine and checked against each page:

- **252 published** (76 in PR #864, 149 in #866, 27 in #867), as a building
  fact when the lot matches and the roll year fits, as site history when the
  standing building is later;
- **65 declined** as already on the page from the *Daily Pacific Builder*,
  *Building and Industrial News* or the same *Call* issue, which also
  confirms those placements;
- **160 held** on parcels with no page (`extra.placed_apn`, with the
  corrected location and `extra.reading_note`);
- the rest stay unresolved: about 30% of readings print no offset or
  quadrant, and about 20% name a crossing that no longer exists (Angelica,
  Clara Avenue, West Avenue, Commercial east of Drumm, Fulton at Van Ness).

A lot printed as "an irregular lot" has no measurable depth; it is placed by
the start of its frontage only, and counted only where that point falls well
inside one parcel and the roll year fits the contract. Contracts that name a
building (Chronicle, Phelan, Hearst, Westbank, Olympic Club, Southern Pacific
hospital, Merchants' Exchange) were placed on that building's page by name.
Printed street numbers of 1907–1908 were used only where the number is the
page's own address today and the roll year agrees. Left: about 25 printed
street numbers with no page or no match, and named buildings with no page
(Hotel Stewart annex, Keating building, Lick building, Star of the Sea
convent, the Orpheum of 1909).

### Cautions for the 1911 section

- **After 1909 the numbers are today's numbers** — and still more than half
  did not resolve. Of 135 findings, 66 have no EAS record at their number,
  nearly all downtown and South of Market, where a later building took several
  lots and their numbers with them (Market between First and Fifth, Mission,
  Kearny, Sansome, Howard). That is the design, not a defect.
- **The same building is printed two ways.** "The Sachs building" is 110 Geary
  in January and 140 Geary in March; a sanatorium's lease is 1811 Van Ness in
  November and 1110 Van Ness in December; St. Joseph's is 260 Tenth in July
  and 250 in November. Planning's name settled the first; the other two stay
  unresolved.
- **The roll dates the sales.** Three buildings the section sold in 1911 are
  dated 1911 by the assessor (1637 Clay, 3731 17th, 3949 18th) — new
  buildings on the market. Seven were rebuilt after 1911; those sales and
  leases were declined or framed as the building before.
- **A notable owner appears in a sale notice.** "The marine view residence of
  Alfred Sbarboro, 3160 Jackson" — taken as a notable past resident, the
  buyers left out.

### The 1912 section — what changed from 1911

Same Saturday section, same header (misspelt on eight Saturdays: `ANF`, `AMD`,
`AN D`, one with no header surviving at all — find those by the page after the
Bay-cities news). Three things differ, and the second is the one that pays:

- **From April it runs three pages, not two:** the city page, a country-land
  page (Stockton, the San Joaquin, Richmond — no city addresses) and the
  improvement-club column. Read the first and third; the second is advertising.
- **The building-news column is richer and is almost all corners.** 1912 is
  the pre-exposition building boom, and the column names the architect for
  most new construction — Bugbee & Bugbee's Landseer, Meussdorffer's Hotel
  Justice and Hotel Henry, Willis Polk's Insurance Exchange, MacDonald &
  Applegarth's Clift. None has a number. `research/tools/corner.py` places them
  on lot area and roll year: 19 of 27 unnumbered entries went onto parcels,
  five of them on pages that already credited the same architect.
- **The lease columns are thinner on firms and thicker on private leases**
  between named people — about 90 bare leases left out. What survives is the
  firms (Ford at 53 Bluxome, the U.S. government at 615 Sansome, Sutro & Co.
  moving 412 → 410 Montgomery) and named buildings.

### Cautions for the 1912 section

- **The same lease printed with two numbers again:** the Standard Wall Paper
  company's ground floor is 710 Mission on 19 October and 719 Mission on
  2 November; the South of Civic Center club's hall is 1423 Folsom in June and
  1243 Folsom in September. Both left unresolved with the conflict recorded.
- **The same building on two corners:** the Voorman hotel is the northwest
  corner of Mission and Fourth in September and the northeast in November.
  Every corner there has been rebuilt, so it did not need deciding.
- **A demolished building's corner can carry a page that already dates the
  predecessor.** 121 Golden Gate's page is the 2014 parcel but its National
  Register entry is the 1912 building; the Moose hall went on it as the 1912
  building, with the two accounts of its first use in `unknowns`.
- **Thirteen resolved findings were declined** because the roll dates the
  building on the parcel after 1912 — Metreon, 1970s complexes on Golden Gate,
  the 1924 building on the Realty Building's lot.

### The 1913 pages — what changed from 1912

The batches hold only **1–15 February and 16 July–8 December 1913**: 24
Saturdays, not 52. Three things differ from 1912:

- **The header goes after February.** "REAL ESTATE AND FINANCIAL SECTION"
  heads the page on 1, 8 and 15 February and then disappears. From July the
  realty news runs on one or two unheaded pages among the residence-park and
  country-land advertising (St. Francis Wood, Ingleside Terraces, Richmond
  tracts). Find it by its headlines — `SALES BY …`, `… LEASES MADE BY …`,
  `FEATURES OF SAN FRANCISCO'S BUILDING ACTIVITY` — not by the header, and
  skip the classified pages, which score high on addresses and carry nothing:
  a page with more than about 40 uses of "rooms" is want-ads. On 16 and 30
  August, when the paper ran ten to twelve pages, no realty page was found.
- **Far fewer numbers.** 186 numbered mentions on 32 pages, against 761 on
  131 in 1912; the brokers' columns give most sales as "the north line of
  Turk street, 180 feet east of Webster", so the corner-and-offset share
  rises to 37 of 59 findings. `research/tools/corner.py --to` lists the whole
  block face, and the sf-parcels shapes measure the offset (worked below).
- **Picture captions carry architects with no lot.** "A new apartment house
  at Hyde and O'Farrell streets. W. G. Hind, architect." Year and use alone
  do not place one; both 1913 captions stay `unresolved` with the likeliest
  parcel named.

### Cautions for the 1913 pages

- **The offset is the check where the lot is not.** The Ellsworth sale (1911)
  and the 24th Street and Mission Street sales (1913) were placed by
  measuring along the block face on the `acdm-wktn` shapes from the corner:
  the lot whose front begins at the stated distance is the parcel. Lots begin
  on round multiples of 25 feet from a 25- or 27:6-foot corner lot; an offset
  that falls on no lot line (80 feet east of Taylor, 1913) is a misprint or
  an OCR digit, and the entry stays unresolved.
- **Where the offset and the lot disagree, say so on the page.** The
  Ellsworth apartments are "147 feet east of Polk" and 45 by 128 feet; the
  only 45 by 128 lot on that block face begins 48 feet from Polk. The lot, the
  storeys and the unit count agree, so it was placed, and the disagreement is
  in the page's `unknowns`.
- **Pages confirm more often than not.** Of the 13 placements by hand, five
  landed on pages that already carried the same architect or owner from
  another source: Havens (the Flatiron Building), Smith and Stewart (the
  Metone), Blaisdell's Shreve factory, the Drexler–Colombo Building, and
  The Paul's 60 rooms.
- **A notable name on a vanished house goes on the lot as site history.**
  The Levi Strauss residence at Post and Leavenworth burned in 1906; the 1913
  sale notice is the published source that places it on the Matsonia's lot,
  so it is `building.site_before` plus a dated entry, not a
  `notable_residents` row.

### The 1910 section — what changed from 1911

- **Three pages a Saturday, found by the head and what follows it.** Only the
  first page carries `REAL ESTATE AND FINANCIAL SECTION` near its top; the next
  two are the rest of the section, up to the page headed `EVENTS IN THE COUNTIES
  BORDERING ON THE BAY`. Special Richmond (5 March) and Turlock (30 April)
  editions push the city pages later, so also take any non-classified page
  dense in broker vocabulary (lease, sold, architect, lot). A page with more
  than about 40 uses of "rooms" is want-ads, as in 1913.
- **The building-news column is three times as dense as 1912's**, about 150
  architect or corner passages in six months, and it is the section's real
  value: MacDonald & Applegarth, Bliss & Faville, D. H. Burnham & Co., Reid
  Brothers, Righetti & Headman, the Rousseaus, N. W. Sexton, Cunningham &
  Politeo. Placing all of them is more than a run. The January–June batch took
  the entries naming an architect, a building, an institution or a firm, and
  left the permits that name only a private owner.
- **Fewer numbers, more ranges.** The sale columns give flats as "1325-27-29"
  and the resolver finds many such ranges split across parcels today; about
  half the numbered entries have no EAS record at all (Western Addition and
  downtown lots taken by later buildings).

- **Re-tested 2026-11-07, and nothing moved.** The batch's 41 corner.py
  placements were placed by hand before the structured corner fields
  existed: no `street_name`, no `extra.cross_street_name`, no `corner_quad`
  or `side`. `--retest` could test none of them and said only "41
  untested". 35 now carry the fields, read from `address_as_written`, and all
  35 pass. **The same is true of every file still in the queue**:
  `h2-real-estate` (39 placements, 0 with fields; filled and re-tested
  2026-11-09), `permits` (42, 0; filled and re-tested 2026-11-10),
  `offsets` (16, 0 — their `cross_street` is free text like "HYDE (block
  face to LEAVENWORTH)"), and the 1911 (167, 0), 1912 (199, 0) and
  1913 Feb/Jul–Dec (65, 0) contract lists, which keep the cross street only
  as `cross_street_as_printed`. Each re-test there begins by filling the
  fields from the record; `--retest` now counts the gap as `no fields`.

### Cautions for the 1910 section

- **The realty columns put the private buyer between the address and the
  price**, so a raw quote of fixed length carries the name. Cut or splice the
  quote round it (see LESSONS). About 30 of 172 needed it.
- **The same building is placed two ways again.** The Rousseaus' apartment
  hotel is the northeast corner of Pine and Leavenworth in their February list
  and the northwest in April and May; the Wolf company's building is the
  northeast corner of Bush and Mason and "50 feet east of Mason" in one issue;
  the Schmiedell estate's is the southwest corner of Post and Jones and "78 feet
  west of Jones" (the lot's frontage, as the parcel's exact 78 by 137:6 shows).
  The conflicts are stated on the pages.
- **A corner the city lists under one street only.** The Mission Turnverein
  (the Women's Building, 3541 18th) never appeared at 18th and Lapidge in
  `corner.py`; its page was found by name.
- **Planned storeys are not built storeys.** O. D. Baldwin's hotel (321 Grant)
  was let as eight storeys and the roll counts ten; the Sutter Hotel corner was
  planned at eight and has nine. Descriptions say "planned".
- **The Keystone, the Herald Hotel and 245 Leavenworth** were already on their
  pages from other sources and were declined. Eight placements landed on pages
  already crediting the same architect (3106 16th, 317 and 245 Leavenworth,
  3541 18th, 100 New Montgomery, 414 Mason, 524 Post, 1369 Hyde), which is the
  best check a corner placement gets.

- **Re-tested again 2026-11-08, with the offset and reach checks:** nothing
  moved. 0081, the Savings Union on 1 Grant, is 135 ft from the
  Market–Grant–O'Farrell node, which DPW draws as one point in the middle of
  Market — kept on Planning's SAVINGS UNION BRANCH, roll 1910, like the Claus
  Spreckels Building at Market and Third.

### Cautions for the second half of 1910

- **The section stops sitting still in July.** January to June it is three
  pages in a fixed place; from July it is two to four pages starting anywhere
  from p. 8 to p. 13, and the `REAL ESTATE AND FINANCIAL SECTION` head is
  missing on many Saturdays. Find it by its headlines (sales, leases, building
  news, improvement clubs). **Page 6 is the bay-counties page every week** —
  Oakland, Berkeley, Alameda — and looks like the section at a glance.
- **A loan names the security, not the building.** The YMCA's loan on
  8 October is secured on a lot in Mason Street, and a quick reading places the
  YMCA there; the building the money is for is on Golden Gate Avenue. Read the
  whole loan sentence before taking its lot as the site.
- **Prices and sides change between issues.** The Fell and Franklin corner is
  $30,000 in July and $17,500 in October; the Goodrich lease $45,000 and then
  $37,200; the Turnverein's hall "west of Devisadero" in October and "north
  side, 200 feet east of Devisadero" on its December permit; the Bryant school
  "at the corner of York" on 10 December and at 22nd and Bryant a week later.
  Each finding records what its own issue printed; the page says which.
- **Lot area is the only corner check that works.** 54 hand placements this
  batch, most of them an exact match of the record's "46x137:6" or "62:6x106:3"
  against the roll's `lot_area`. Where the record gives no lot size, the
  corner's parcels were not chosen between, however likely one looked.
- **The roll files some corner parcels under the other street.** The manifest
  took Pine for 1100 Pine / 1005 Jones and McAllister for 856 Divisadero;
  both were moved to the roll's `property_location` before seeding (see LESSONS).
- **Re-tested 2026-11-09: the July–December batch lost two.** Its 39
  placements were filled from `address_as_written` the same way: 35 ok, 2
  kept by name at Market's multi-street nodes, 2 retracted (0013, 1023
  Market; 0415, 401 O'Farrell — see the Verified line). **Read the whole
  passage before filling a cross street**: 0240's "Eecond and Xmoma" reads as
  Tehama until the same paragraph prints "Second and Na totna"; the
  placement was on Natoma and passes there.

### The 1910 permits re-read (#407)

The two 1910 batches left out every entry naming only a private owner. This
pass re-read the same pages for them — building contracts, permits, building
loans and the brokers' sales of buildings, wherever the record gives a corner
or an offset **and** a lot size — and placed them in bulk with
`research/tools/corner.py --batch`.

- **The Building Contracts list is inside the Real Estate Transactions
  column**, after the deeds, under a head the OCR mangles (`Butldlnsr
  Contract*`, `Bnlldiiipr ' Contracts`, `BUILDING CONTRACTS RECORDED
  YESTERDAY`). Each entry is owner "with" contractor, a dash, the work, and the
  lot as the deed gives it: "In N line of Sacramento street, 110:4 W of
  Montgomery, W 20:1½ by N 60; $5,000". The owner comes first, so the raw span
  starts at "with". The deeds above it end in a nominal `$10`, `gift` or
  `grant` and carry nothing; filtering out a lot followed by one of those
  leaves the contracts.
- **The loan column is weekly from the summer**, and a building loan names what
  the money is for ("to build three frame flats of six rooms … on lot 62:6 by
  93"). A loan that is a renewal, or names no purpose, says nothing about a
  building and was not taken.
- **The earlier batches missed more than their notes say.** Both claimed every
  entry naming an architect, and this pass found C. A. Meussdorffer's 1
  January list of six buildings, Frederick H. Meyer's Sather Building (256
  Sutter), Charles J. Rousseau's Buena Vista Avenue house, the Rousseaus'
  California and Leavenworth corner and the German House's two 1910 notices in
  neither file. See LESSONS.
- **The side of the street is the check the offset needs.** Two lots facing
  each other have the same offset and often the same area. On the avenues the
  assessor block settles it (the west line of Eighth Avenue is block 1368, the
  east line 1367); on east-west streets, parity (Washington, Jackson, Bush:
  odd on the south side).
- **What placed and what did not.** 43 of 168 lot-bearing entries were placed
  by the measured frontage, the lot area and the roll year together. Of the
  rest, most corners have no parcel of the record's area left with a roll year
  near 1910, and most brokers' sales of flats name a block face ("east line of
  Capp between Twenty-second and Twenty-third") where nine identical lots match
  and nothing chooses between them. 999 Sutter (the Sutter and Hyde corner of
  January) is exactly the record's 62:6 by 87:6, but it was split into
  condominium units in 2013.
- **Old St. Mary's Church had no page.** The 660 California page is the
  rectory lot (0241011); the church is 0241012, filed by EAS as 680 California
  and 614 Grant, and was seeded by this pass.
- **Re-tested 2026-11-10: 1 fact off its page, 1 moved to the right lot.**
  None of the 42 corner.py placements carried the structured fields; all 42
  were filled from the record (`street_name`, `cross_street_name`,
  `corner_quad` or `side`, the printed offset to the inch, `direction`,
  `lot_ft`) — 0026's offset and 0052's 74⅔ ft come from the sibling record
  each placement already cites. First run: **39 ok, 2 disagreeing, 1
  untested**; flipping every quadrant and side made all 41 directional
  entries disagree. **0118 moved**: "NW line of Madrid, 125 NE of Persia" sat
  on 523 Madrid, which is on the odd (SE) side *and* in the block SW of
  Persia — diagonally across the intersection, the placement having looked
  along the block face toward Russia instead of Brazil. The record's lot is
  472 Madrid (6080016), 125–150 ft from Persia's line, roll 1910; page seeded,
  contract moved. **0141 retracted** off 4117 18th: "their 50 by 75 foot lot
  at Eighteenth and Collingwood" was placed on a 3,750 sq ft lot that fronts
  18th three lots east of the corner (outline 156 ft from the node); the two
  3,750 sq ft corner lots are roll 1913 (SE) and 1967 (NW), so nothing was
  taken in its place. **0166** ("Eighth avenue, 75 feet south of Lake", no
  side printed) was untested; `--retest` now runs the offset check on a
  record with an offset and no side, and it passes (75–100 ft from the block
  line, the record's 25 by 95 exactly; the west-side lot is 1902 and twice
  the width). Re-run: **41 placements, 41 ok.** 1 of 42 retracted, 1 moved.

### The 1911 Building Contracts lists

Read 2026-09-28, every page of 1911. What a run on these lists needs to know:

- **Find the list two ways.** Its heading survives the OCR on about half the
  days, and when it does it is often unrecognisable (`nnlldlnjc Contract*`,
  and on other days nothing at all, the column interleaved with shipping news).
  A heading-free pass on the entry's own shape — `with CONTRACTOR—WORK …
  (line|corner) of …; $AMOUNT` — finds the rest; the union of the two, merged
  into page-blocks, is what to read: each found entries the other missed (329
  of the heading pass's were not in the shape pass's output).
- **Read, don't regex.** A parser for the location got fewer than a third of
  the entries through the OCR. Reading each block into fields (side, street,
  offset, direction, cross street, lot, storeys, material, use, contractor,
  amount) got all of them, and the reading is what the placement runs on.
- **The owner comes first and is usually a private person**; the quote starts
  at "with". Where the owner is an institution or a company — a church, a
  college, a club, a realty company, the United Railroads, the German House
  Association, the Olympic Club — it is kept in `extra.owner_firm`, and it is
  often the best thing in the entry.
- **A building gets several contracts**, one per trade, over months: the
  general contract, then plumbing, glazing, elevators, painting. Publish one
  entry per building (the general contract, else the earliest) and fold the
  rest in; a page with six plumbing-and-painting rows says less, not more.
- **Placement is `corner.py --batch` with `dir`**, added for this batch: the
  record's "183 W of Guerrero" measured along the street from the crossing,
  with no far street to type. A single parcel matching the roll year within
  two years and the offset within 4 ft placed 242 entries to one candidate;
  checking its EAS point against the side of the street the record names
  refused 58 of them, and a storey count off by one and a half or more
  refused a few more. One placement landed on a page whose builder was
  already credited from another source — Hauser and Race at 3771 Mission,
  which the OCR prints "Hauler ft Race" — and eighteen on pages crediting
  only an architect, none of them disagreeing with the contract.
- **Where it fails:** most entries (699) have no parcel on the corner or block
  face matching the record's lot or offset with a roll year near 1911 —
  the building replaced, or the lot re-cut. The avenue districts and the
  north side of the city place best; South of Market and the Mission's
  alleys, where the lots were redrawn, hardly at all.
- **"First street" is not "First avenue".** First Avenue is Arguello
  Boulevard, First Street is downtown's; an alias keyed on the name alone put
  downtown contracts on Arguello until the street type was carried through.

### The 1912 Building Contracts lists

Read 2026-10-02, every page of 1912 the three batches hold (nothing after 15
December). Same method as 1911, and the same list: owner with contractor, work,
building, line or corner, lot, amount. What was new:

- **Trim the heading windows.** A heading hit opened a 6,000-character window
  that ran on into sports and shipping news; cutting each block at the first
  gap of more than about 1,100 characters between dollar amounts halved the
  text to read without losing an entry. Don't chain amounts *backwards* to find
  a block's start: the deeds column above the list ends every deed in "$10",
  and the chain walks up the whole column.
- **Numbered streets need their type.** EAS files Eighth Street and Eighth
  Avenue under one `street_name` (`08TH`), and the contracts print "Eighth
  avenue" and "Eighth street" both. `corner.py` now takes a trailing EAS type
  (`08TH AVE`); a numbered cross street printed with no type is tried both
  ways and kept only where exactly one meets the main street.
- **Readers diverge on corner lots.** The list prints a corner lot's two
  dimensions in compass order ("N 30 by W 70"); some readers put the frontage
  first and some kept the printed order. The lot-area match doesn't care, but
  `lot_as_recorded` is not a reliable front-by-depth on corner entries.
- **The lettered streets are only aliases for geometry.** A, B, I, J, L, N, P
  and T streets (renamed Anza, Balboa, Irving, Judah, Lawton, Noriega, Pacheco,
  Taraval in 1909) still appear in 1912, as does Thirteenth avenue (Funston).
  A corner on them is measurable; a street *number* on them ("558 B street")
  is not today's number until a cross street says so, and stays unresolved.
- **Contractor names come through the OCR worse than the rest.** About one in six
  of the published entries had a name garbled past repair ("W T lllla I*.
  Gott"); the page says "a builder" and the finding keeps the name as printed.
  A name is corrected on the page only where another entry prints it legibly.
- **Where it fails** is the same as 1911: 729 entries have no parcel matching
  the lot or offset with a roll year near 1912, and the expunged South of
  Market alleys (Ecker, Webb, Chelsea place) cannot be
  measured at all.

### The 1913 Building Contracts lists

Read 2026-10-02, every page of 1913 the two batches hold (`curiv_dardanelle_ver01`
for 1–15 February, `curiv_grimes_ver01` for 16 July–8 December: 147 issues,
2,895 pages). Same method as 1912. What was new:

- **The list is not daily in the short issues.** In August, September and
  October the *Call* often ran ten to fourteen pages and carried no Real
  Estate Transactions column at all; 63 of the 147 issues have no list. Check
  for the column before counting a day as missed.
- **Don't trim the blocks — read the untrimmed spans for continuations.** The
  1913 column is split around railway timetables, steamship sailings, auction
  notices and weather reports, and resumes after them mid-entry ("Mrs. Mattie
  Feeley with J. E. Johansen—To [timetable] erect a three story…"). The 1912
  trim at the first long gap between amounts cut those halves off, and once
  dropped a second Building Contracts list printed lower on the same page
  (5 September). A third pass over the full spans for contract paragraphs
  outside the trimmed blocks recovered 27 entries, the Carpenters' Hall at
  McCoppin and Valencia and the Maritime Hall on Clay among them.
- **Corner records with no lot need the corner lot, and the roll year can't
  find it.** The corner lot is the parcel EAS addresses on *both* streets:
  1185 Pine / 946 Leavenworth, 1351 Powell / 801 Broadway, 895 Dolores /
  3492 22nd Street. A radius around the estimated crossing takes in a dozen
  parcels, and the crossing itself can sit 100 ft or more off the corner, so
  distance from it proves nothing. An alteration is to an *older* building:
  match it on the corner lot, never on a roll year near the record's.
- **Landmarks fail the year test, so look them up by name.** The roll gives
  St. Joseph's Church 1913 but under a retired parcel; the Flood residence's
  parcel has no roll row at all (tax-exempt), and EAS still names the retired
  0564024 for 2222 Broadway; the Exposition Auditorium, the Palace of Fine
  Arts, the Mills Building, the Palace Hotel and the Leesmont are named in the
  entry. Ten of the batch's best facts would have been left unresolved by the
  geometry alone.
- **The Panama-Pacific International Exposition company let 26 contracts**
  in these months — the Machinery, Transportation, Mines, Horticultural and
  Fine Arts buildings, the Court of the Four Seasons, the Auditorium. Only the
  Palace of Fine Arts and the Auditorium survive; the rest are unresolved by
  design.
- **Where it fails** is where 1911 and 1912 failed: 96 entries have no parcel
  matching the lot or offset with a roll year near 1913, and 57 single
  candidates were refused.

### The 1910 Building Contracts lists

Read 2026-10-03, every page of 1910 the four batches hold (365 issues, 8,437
pages). Same method as 1911–1913. What was new:

- **The 1910 OCR breaks "with"** (`wita`, `wlta`, `witn`, `irtth`, `\rlth`),
  and the entry-shape pass has to accept those to find the lists — at which
  point it also matches rooming-house ads ("Front suite, with regular kitchen
  — … $20") by the hundred. A block was kept only where it carried **two or
  more "line of" / "corner of" phrases**, which the deeds column above every
  list always does and an ad almost never does: 876 shape-only blocks dropped,
  every one sampled an ad. The filter also dropped short real lists printed
  under a heading (22 January, the Odd Fellows' hall contract), so heading
  blocks carrying the entry's `with … — … $` shape were rescued: 43 of them.
- **The Saturday lists were already read.** #407 and #412 re-read the Saturday
  Real Estate and Financial Section, Building Contracts list included. 45
  entries were the same printing as an entry in an earlier 1910 batch and were
  set aside; 4 more landed on pages that already carried the same contract on
  the same day and were declined. The earlier batches' unresolved entries carry
  no `street_name`, so the match has to be on the address text.
- **Institutions are thick in 1910**: the Pacific-Union Club rebuilding the
  Flood house, the Bohemian Club's first clubhouse on Post and Taylor, the
  Olympic Club, Grace Cathedral's first excavation, St. Mary's, Mary's Help,
  the French and the Southern Pacific hospitals, the Ingleside police station.
  They fail the roll-year test (tax-exempt parcels, later buildings, whole
  blocks) and were placed by name — Mary's Help by its printed lot, 160 by 280,
  which is exactly its parcel's 44,800 sq ft.
- **Where it fails** is where the later years failed: 341 entries have no parcel
  matching the lot or offset with a roll year near 1910 and 253 single
  candidates were refused. 400 could not be measured at all — 1910's OCR loses
  more offsets and corner quadrants than 1912's.
- **Readers stop on a shared rate limit.** All twelve hit the session limit at
  about 40% of their shards; each had written its blocks with a marker, so
  trimming to the last marker and resuming each reader with its context lost
  nothing (see LESSONS).
- **Re-tested 2026-11-06: 6 facts off their pages, 2 moved to the right
  corner.** `corner.py --retest` found 9 of 207 placements in disagreement;
  8 were confirmed on a re-read, 1 kept. Wrong quadrant or side: 479 Fulton
  is the SE corner of Octavia, not the NE (the NE is one 1974 parcel, 450-550
  Fulton); 1427 6th Avenue is the west side where the record says the E line
  (the east-side lot at 150 ft, 1426, is of 1907 and four storeys); and 1401
  Hyde is the NW corner of Washington — the SW is **1369 Hyde, which Planning
  names KEYSTONE APARTMENTS, the building the record names**, so the
  painting contract moved there. Lots one to five lots from the corner the
  record names: 415 O'Farrell (the SW corner lot, 401 O'Farrell, is roll
  1910 and six storeys like the record but 6,372 sq ft against 75 by 72, and
  this source's own December loan record calls it 72 by 92 — not re-placed);
  71 Parnassus (the SE corner lot, 81-97 Parnassus, is the record's 30 by 100
  to the square foot, but roll 1907 — left with the refused single
  candidates); 439 Union (the SW corner of Kearny is 401 Union, 1979
  condominiums); **2727 Union, whose contract moved to the corner lot, 2759
  Broderick** — 32:8 by 87:6 on the parcel shapes, the record's lot, roll 1910
  (page seeded); and 2280 Mission, two lots north of 19th, whose 2,208 sq ft
  matched the record's 24:6 by 90 while the corner lot is 41 ft wide and of
  1906. **That one was declined here and published from the permits batch**
  (`sn85066387-1910-permits-0138`), so the retraction reached a second file:
  `--retest` now prints each disagreement's twins — the same date on the same
  parcel in a sibling batch — so the next re-test sees them. Kept: the Olympic
  Club's contract on 524 Post, placed by name, whose record lot is the club's
  whole 307:6 holding west of Mason; the 100 ft reach is a single-lot test.

### The 1909 Building Contracts lists

Read 2026-10-03, every page of 1909 the four batches hold (365 issues, 7,870
pages), on the 1910 method. What was new:

- **The renumbering barely touches these lists.** The 1909 renumbering is the
  reason this year was left last, but the list prints a line and an offset, or
  a corner, for all but 17 of its 1,253 entries — a measurement from a street
  crossing, which no renumbering moves. Only the 17 numbered entries needed the
  cross-street check, and one survived it (807 Castro).
- **1909's OCR reads a capital N as X.** "X line of" is the north line, and
  "X street" in the Sunset is **N street, now Noriega** — not Moraga, which is
  M. Eight entries were first read as Moraga and corrected. The lettered
  streets were renamed during 1909, so the year's lists print both forms: A
  Anza, B Balboa, C Cabrillo, D Fulton, H Lincoln Way, I Irving, J Judah, K
  Kirkham, L Lawton, M Moraga, N Noriega, P Pacheco, Q Quintara, S Santiago, T
  Taraval, U Ulloa, V Vicente, W Wawona. "First avenue" is Arguello.
- **Alterations need `built_by`.** corner.py's offset-only and corner-only
  modes filter on the roll year, so an alteration to a building of 1900 could
  never be placed in them. corner.py now takes `built_by` in place of `year`
  on a batch line: any roll year up to it passes, none after. 24 alterations
  were re-run with it.
- **A lot with one illegible dimension** still says something: the frontage it
  does print must not be wider than the parcel's by more than 5 ft. The rule
  only applies where a dimension is unknown — with both printed, the lot-area
  test already decides, and a lot printed "W 75 by S 46" gives its depth
  first.
- **Ina Coolbrith** let the contract for her house at 1067 Broadway on 15
  September 1909, the year the NRHP nomination on that page puts her there:
  the only parcel the offset and the side allow, and published as a notable
  owner, as the Sbarboro contract was in 1911.
- **The Chinese Free Masons' Society** built on the W line of Spofford, 62:6
  S of Washington, lot 75 by 61:9 — parcel 0210021, 39 Spofford, whose 4,630
  sq ft is exactly that lot; the society's headquarters is at 36 Spofford,
  across the alley. Published on 39, with the conflict in its `unknowns`.
- **Downtown is named, not measured.** 53 entries were placed by the building
  the record names — the Palace Hotel's reconstruction alone has four
  contracts, the Elks' building on Powell six. Several lots carry two general
  contracts a year apart, 1909 and 1910, with different builders (111 Powell,
  1517 Jones, 615 Guerrero); both are on the page and the page says it does
  not know which built the building.
- **Where it fails** is where 1910 failed: 374 no parcel with a roll year near
  1909, 294 single candidates refused, 191 unmeasurable, 67 on streets EAS no
  longer joins.
- **Re-tested 2026-11-05: 6 facts off their pages, 1 moved to the right
  corner.** `corner.py --retest` found 8 of 230 placements in disagreement,
  and every one was confirmed on a re-read. Three in the wrong quadrant or on
  the wrong side: 2300 Lombard is the NW corner of Pierce, not the NE (the NE
  is 2298 Lombard, condominiums of 2007); 760 8th Avenue is the east side, the
  evens, where the record says the W line (the west-side lots at 200 ft are of
  1936 and 1978); and 500 Guerrero is the SW corner of 17th, so Hudson's
  contract moved to 494 Guerrero, the NW corner, roll 1909 and three storeys.
  Five lots two to four lots from a corner held by another lot: 222 Powell
  (the corner lot, 200 Powell, fits the 27:4 by 77:6 but is of 1933), 1624
  Sacramento twice (the corner lot 0621013, 1688 Sacramento, *is* the record's
  77:8½ by 85 to the square foot, and carries a 1995 building), 746 Commercial
  (the NW corner lot is twice the record's 41:11 by 30), and **3560
  Washington, whose 50 by 127:8½ matches the record exactly and is still the
  wrong lot**: every full-depth lot on that block face is 127:8½ deep and most
  are 50 wide, and the NE corner itself, 3590 Washington, is of 1909 but
  re-lotted as condominiums. An exact area is evidence of a lot only where the
  lots around it differ.

### The 1908 Building Contracts lists

Read 2026-10-04, every page of 1908 the three batches hold (`indio`,
`jenner_ver01`, `llano_ver01`: 7,636 pages), on the 1909 method. What was new:

- **The 1908 OCR loses the heading and the amount on the same day.** A
  locator keyed on the heading or on "; $amount" missed whole lists (19 and 27
  March, 7 and 11 August, 31 December). Two more shapes found them: a "with"
  followed by a dash and a work word ("— To erect", "— All work"), and a
  heading with a "with … —" inside the next 400 characters (8 blocks kept that
  way). The union is 403 blocks on 299 days, 2,345 candidate segments.
- **Entries whose "with" is lost hide between segments.** Cutting a block at
  each "with" puts an entry that lost its "with" into the gap before the next
  one; a scan of every gap longer than a line (`gaps.py` in the session) found
  them, and they are read with an anchor on their first words.
- **1908 reads N as X too,** and the lettered avenues were not yet renamed: A
  Anza, B Balboa, C Cabrillo, H Lincoln Way, I Irving, J Judah, M Moraga, N
  Noriega, T Taraval. Union Square avenue is Maiden Lane, Ridley street is
  Duboce, Point Lobos is Geary, Dupont is Grant, Army is Cesar Chavez,
  Montgomery avenue is Columbus, Howard south of Thirteenth is South Van Ness.
- **The quote's end is where the privacy risk is.** The quote starts at
  "with", but where the OCR garbles the amount, a quote cut at the next
  "with" carries the *next* entry's owner at its tail. Cut at the first
  separator after the location that a figure follows, else at the first ";"
  after the location; 126 quotes were cut by hand, and every tail was scanned
  for a capitalised name before publishing.
- **Downtown is named again,** 91 entries on 19 buildings: the Phelan, Palace,
  Metropolitan Life, Hibernia Bank, White House, La Granada, Fairmont, Bank of
  California, Hewes and YMCA buildings, the Columbia Theater (its $183,524
  general contract), the Cliff House, Old St. Mary's, the Elks, and the
  French, St. Mary's, Mary's Help, Children's and Southern Pacific hospitals.
  The record's corner disagrees with the building three times (Metropolitan
  Life prints NE, it stands NW); the name wins and the method says so.
- **Only 33 entries print a number,** and the renumbering guard refuses 31 of
  them; 3 Presidio Terrace is placed on the tract-lot key, as in 1909.
- **Where it fails:** 550 no parcel with a roll year near 1908, 485 single
  candidates refused, 423 unmeasurable, 116 on streets EAS no longer joins, 63
  matching several parcels.
- **Re-tested 2026-11-03, and 30 placements came off.** This batch was placed
  before the centreline test existed. `corner.py --retest` (against the DPW
  street centrelines, `3psu-pn9h`) found 34 of its 441 corner.py placements
  in disagreement: 16 in the wrong quadrant or on the wrong side of the
  street, 18 whose outline stops more than 100 ft short of the corner. Each was
  re-read against the parcels actually at the corner. In 30 of them another lot
  holds the corner, or the parcel sits across the street the record names.
  Those 30 are `unresolved` again, and the 25 that were published are off
  their pages. Examples: the Union Trust contract on 1 Montgomery (below,
  under 1907); three different corners of Sutter and Grant all filed on block
  0294, which fills one quadrant; 1450 Leavenworth, 1510 Shrader and 306 Fell,
  each on the far side of its street. Four stand: the Claus Spreckels
  Building's four entries at 701 Market, whose 75 by 70 lot matches exactly
  and is the corner of Third and Market; Market's width puts it 125 ft from
  the node. The batch now has 498 resolved and 367 published on 367 pages.
- **Re-read 2026-11-09: two offset placements off.** The 2026-11-08 offset
  check flagged 651 5th Avenue (1285, "W line, 230 S of Balboa") and 243 7th
  Avenue (1540, "W line, 232:6 S of California"). Both were placed on
  corner.py's EAS crossing estimate, which put the printed offset on 651 and
  243; on the parcel outlines measured from the DPW node their parcels (since
  re-cut, the pages on the successors 1639059 and 1426061) front 70 and 20 ft
  past the printed lot. Measured with `corner.py A B --along S`, the printed
  lots are 639 5th Avenue (5 ft off, roll 1906) and 241 7th Avenue (4.5 ft
  off, and rolled 1911) — both past the 4 ft the batch was placed on — so
  both came off without a re-placement. The batch now has 496 resolved and
  365 published. **Measure an offset from the block's first
  lot, not the node**: California's line is 74 ft from its 7th Avenue node.

### The 1907 Building Contracts lists

Read 2026-10-04, every page of 1907 the three batches hold (`hercules_ver01`,
`indio_ver01`, `mecca_ver01`: 7,417 pages), on the 1908 method. What was new:

- **The list does not run every day.** It vanishes on Mondays and on several
  late-1907 days, and in December it shrinks to one or two entries under a
  broad real-estate heading. 567 blocks on 317 days; two more shapes than
  1908 were needed to find them: a storey count with "line of" or "corner of"
  within 200 characters, and the location word as the OCR spells it ("Une",
  "llne", "comer").
- **Real-estate news paragraphs mimic entries.** "with the opening of the new
  year …", a strike report, a funeral notice: 275 of 2,523 segments were news
  and 281 advertisements. Sunday lists set an entry as "with X, to erect …"
  with no dash.
- **Run-on entries.** 50 entries lost their "with" to the OCR ("vtfth",
  "wia", "-rlth") and sit inside the segment before them. Each is found by
  its contractor's surname before the first quote is ended, so that quote
  stops short of the run-on entry's owner.
- **A garbled amount can have no figure in it** ("sss,ooo", "$4ROO"). Quotes
  are trimmed after their last figure where a name follows, and 45 were
  started or ended by hand.
- **Downtown is named,** 24 entries placed on 15 buildings whose page carries
  the name: the Palace Hotel ($144,280 for ornamental iron and elevators), the
  Phelan, Hewes, Postal Telegraph, Flood, Adam Grant and Central Realty
  buildings, the Hibernia, Humboldt and California banks, La Granada and St.
  Francis hotels, the Claus Spreckels building and annex, Mary's Help
  Hospital and the Alaska Commercial building. The Phelan building's five
  "SW corner of O'Farrell and Grant" entries went first to the Kohler & Chase
  building next door, through corner-only mode. A corner record that prints
  a lot that can't be measured now needs its storeys to agree exactly.
- **The Union Trust building is demolished, and gets no page.** Post Street
  ends at Montgomery, so the record's "NE corner of Montgomery, Market and
  Post" is the corner of block 0291, east of Montgomery: today 2–8 Montgomery
  (0291007), built 1967. The 1908 batch had put it on 1 Montgomery, which is
  block 0292, *west* of Montgomery, where the page records the First National
  Bank's 1908 building on the Masonic Temple's lot. That fact came off the
  page on 2026-11-03. Nor is it 744 Market: that is the Union Trust Company's
  *new* building of 1910, at Grant Avenue, on a lot that before the fire held a
  one-storey wooden shop. The three 1906 and four 1907 entries stay
  unresolved, with that reason recorded.
- **Re-tested 2026-11-04: 9 facts off their pages, 3 moved to the right
  corner.** `corner.py --retest` found 18 of 274 placements in disagreement.
  Re-read against the parcels at each corner: 11 are retracted — six where the
  placed lot is two to four lots from a corner held by another building (10
  Rondel, 270 O'Farrell beside the six-storey Hotel Gloster, 423 Gough, 775
  Frederick, 1407 Noe, 6100 California at the 23rd Avenue end), three in the
  wrong quadrant or on the wrong side (4212 25th is the NW corner; 562 Grant the
  SE, twice; 570 7th Avenue the east side), and the already-declined SW-corner
  Drumm entry on 2 California, which is the NW. **The corner lot at 401 Gough
  (0808005) matches the 26 by 90 exactly but has no 2025 roll row**, so that
  1907 four-storey frame goes nowhere. Three were re-placed where the right
  parcel fits the record as well as the method asks: 1385 Clay's contract to
  0216006 (1301 Leavenworth / 1416 Clay, 4,743.75 sq ft — 57:6 by 82:6, the
  record's ?7:6 by 82:6), 800 Grant's to 0225001 (749 Grant, the SW corner's
  one parcel, 1907, two storeys), and the Italian-American Bank's fixtures from
  the Potter Building (block 0228, the NE corner) to 456 Montgomery, the bank's
  Landmark No. 110 site, already carrying its 1906 granite contract. Four
  stand: 1049 Market (twice) and 870 Broadway, where the test's street axis was
  a kerb-return arc (fixed in `corner.py`), and 1377 Harrison, 103 ft out but
  inside the record's own 100-ft corner lot on two 82:6 streets. The SW corner
  of California and Grant is the Sing Fat Building, whose roll row has no year,
  so its two entries stay unresolved.
- **Where it fails:** 508 no parcel with a roll year near 1907, 459 single
  candidates refused, 444 unmeasurable, 156 on garbled or vanished streets,
  53 matching several parcels, 28 numbers refused or unknown, 11 re-lotted
  as condominiums.

### The December 1912 – July 1913 Building Contracts lists (`elderwood`)

Read 2026-10-05, every page of 16 December 1912 – 15 July 1913 that
`curiv_elderwood_ver02` holds (196 issues, 5,877 pages), on the 1906–1912
method. The batch was in the table under 1900–1905 with "years not mapped", so
the September 2026 pass concluded these months were in no batch at all; its
reel folders say otherwise. What was new:

- **Mid-1913's OCR loses the heading *and* the dollar signs**, so a locator
  keyed on either misses whole lists (24 December 1912, 29 May and 13 June
  1913, where "$" reads as a digit or a letter and the column is interleaved
  with railway timetables). Two things fixed it: a third shape — an amount
  over $100 with a location word and a building word in the 450 characters
  before it, kept only where three such amounts cluster — and then a **sweep
  of every real-estate page** (10 or more "lot in" phrases, or two
  work-and-storey phrases) for contract paragraphs outside the located blocks.
  The sweep found 170 blocks to the located pass's 310, and is where the three
  missing days came from.
- **Re-anchor every quote on the block's own text after reading.** Ten readers
  returned 48 quotes that were not verbatim — a transposed digit, a dropped
  word, OCR line breaks rejoined differently. Matching each quote's first 20
  and last 14 alphanumeric characters back into the block and taking the span
  between them fixed 692 of 731 and confirmed the rest; 25 could not be
  anchored (a quote spliced across two blocks, or one the reader had cut) and
  were left as written.
- **A reader's `note` is not publishable.** Theirs explain garbled digits and
  joins, and some name the owner they decided was private — which is the one
  thing that may not be committed. The notes were used to assemble the batch
  and dropped before the findings file was written.
- **`cross_streets` on a page must be composed, not copied.** Writing the
  finding's `address_as_written` into it put raw OCR on 88 pages
  ("R line of .Tone* nfreet. 75 S of ('Tie«tnnt"). The page's line is built
  from the parsed fields — side, street, offset in feet, cross street, and the
  lot only where it parses as two dimensions.
- **Downtown is named by its hotels:** the New Bachelor Hotel on Post and
  Taylor (seven contracts), the Hotel Mason on Eddy (four), the Arthur
  Apartments on Post (five), the Wigwam Theatre on Mission (five), the
  Insurance Exchange, the Hotel Victoria's underpinning, the Masonic Temple's
  furnishing, the Cartwright and San Fran hotels, and the structural steel for
  the new Mission Dolores church at 16th and Dolores.
- **Where it fails:** 306 not measurable at all (no legible offset, corner or
  lot), 155 no parcel with a roll year that fits, 104 single candidates
  refused, 23 on streets EAS does not join, 15 printing a number that resolves
  to nothing, 5 matching several parcels, 1 a condominium parcel.

### The 25 March 1906 issue (`jenner`)

Read 2026-11-02: the one issue of January–March 1906 any batch holds, a
Sunday, 56 pages. What was new:

- **Sunday has no Building Contracts list.** The list ran Monday to
  Saturday; the Sunday paper's real-estate news is a single unheaded-by-section
  column of the week's sales and leases by broker (p. 54, "Big Realty Deals
  Mark Busy Week"), with a Richmond and Sunset lot-sales list inside it and
  the Alameda County deeds below it. pp. 46–53 are want-ads and church
  notices (271 of the issue's 337 mentions) and p. 16 is a children's prize
  list of home addresses — people, never taken.
- **Three weeks before the fire, most of the column burned.** 15 of its 26
  findings describe property downtown, South of Market, in Chinatown and the
  Tenderloin; under the pre-fire rule they stay unresolved whatever the
  geometry says. What survives is west of Van Ness and in the outer Mission.
- **A notable seller.** "Mrs. I. Magnin has sold her home" at the NW corner
  of Page and Masonic, 57:6 by 100, for $23,500. The NW corner lot is 1099
  Masonic (1223004, roll 1903, three storeys), but its outline measures 49.8
  by 108.3 ft — not the record's lot — so it is unresolved with the candidate
  named. A 1905 or 1906 directory giving the Magnins' house number would
  settle it; the column alone does not. `corner.py PAGE MASONIC` (the
  single-corner listing) omits that lot entirely; the `--batch` mode's wider
  radius examines it.
- **Where it fails:** 15 pre-fire in the burned district, 4 whose lot or
  corner matches no parcel with a roll year of 1906 or earlier (the Fillmore
  and O'Farrell corners went to the Western Addition redevelopment), 3 with no
  offset or cross street, 1 the Magnin lot, 1 a Sunset grading contract on
  whole blocks.

### The 1906 Building Contracts lists

Read 2026-10-05, every page of 1906 that `hercules_ver01` holds (1 April to 31
December: 5,188 pages), on the 1907 method. January to March 1906 survives as one Sunday issue in
`jenner`, read separately (above): it has no contracts list. What was new:

- **The fire stops the list.** It runs to 17 April, is absent from 18 April
  to late June, and comes back in July. 159 blocks on 145 days. Before the
  fire the list sets the owner first, as "M. Ehrenberg (owner) with X
  (contractors), architects Y — all work for …"; afterwards it sets "with X,
  to erect …" with a comma where 1907 has a dash. Both shapes had to be added
  to find the blocks.
- **The owner comes before "with",** so the tail of each segment is the next
  entry's owner. Quotes start at "with" and end at the entry's own amount, and
  every tail was cut. Five notable past owners are kept: Claus Spreckels,
  M. H. de Young, James L. Flood, H. H. Bancroft and A. Ruef, whose
  three-storey frame stable on Filbert Street the page for 721 Filbert
  records as the Hildebrand Stables, in brick.
- **A pre-fire contract in the burned district names a building that burned.**
  Seven placed by geometry on a building of 1906–08 were refused for that
  reason. The exception is the Sentinel Building (916 Kearny), whose steel
  frame was up when its brick work was let on 4 April and which survived.
- **Downtown, corner.py's crossing estimate can be wrong enough to put a parcel
  in the wrong quadrant.** For example, 576 Sacramento came back as the SE
  corner of Montgomery and Sacramento, which is the Italian American Bank's
  corner, and 600 Eddy as a corner it is not on. Every placement was
  re-tested against each street's own centreline, fitted from its EAS points
  and centred between the two sides. A corner needs an outline within 65 ft of
  both centrelines, or EAS addresses on both streets. 23 placements the two
  tests disagreed on were refused (see LESSONS.md).
- **Downtown is named:** the Sentinel Building, the Flood building, the Bank
  of California (Mahony Bros.' general contract, $441,200, 30 August), the
  Claus Spreckels building and its annex, the Mutual Savings Bank, the
  Italian American Bank, the Merchants' Exchange (465 California, placed on
  its printed offset), the French Savings Bank, the Alaska Commercial
  building, the German Hospital and St. Mark's Lutheran Church. 33 entries
  were placed by name or by hand.
- **Where it fails:** 369 had no parcel with a roll year near 1906, 294 single
  candidates were refused, 230 couldn't be measured, 92 are on streets that
  don't meet in EAS, 27 matched several parcels, 23 were refused by the
  centreline test, 20 printed numbers that were refused or unknown, 7 were
  pre-fire and burned, and 6 name a building no page carries.

### Cautions

- **Verify the number against the cross-streets — the ads hand you the check.**
  Most entries say "bet. 19th and 20th" or "near Guerrero." Confirm that
  against the parcel's own coordinates before trusting the match. Where an
  entry gives lot dimensions, check them against the assessor's `lot_area`:
  25x125 against 3,125 sq ft is a parcel identification, not a coincidence.
- **Mission and Eureka Valley street numbers did *not* move in 1909.** The
  general warning in `san-francisco/castro/CORBETT-HEIGHTS.md` still holds for
  renamed streets, but every cross-street check run here resolves to today's
  number
  (824 Valencia "bet. 19th and 20th"; 3460 16th "between Church and Sanchez";
  2995 Folsom "corner 26th"). Check, don't assume, and don't extend this to
  other neighborhoods.
- **Streets were renamed — and one was renumbered with it.** Lexington Street
  was Lexington *Avenue*, and Cesar Chavez was **Army Street**; both are pure
  renames, so the numbers carry over.
  **South Van Ness is not.** It was Howard Street until 1932, numbered as a
  continuation of Howard through SoMa, and it was **renumbered** when it was
  renamed. Measured against the modern block faces in `3psu-pn9h` (94 ads in
  this corpus that give a Howard number *and* a cross street):

  | at cross street | historical Howard | modern South Van Ness |
  |---|---|---|
  | 13th | ~1616–1759 | 193–249 |
  | 16th | ~1919–2004 | 467–499 |
  | 20th | ~2400–2424 | 801–899 |
  | 21st | ~2505–2544 | 901–999 |
  | 22nd | ~2600s | 1001–1099 |
  | 24th | ~2752–2867 | 1201–1299 |

  The offset is roughly −1,600 over 17th–24th but only about −1,500 nearer
  13th–16th, so **subtracting a constant misplaces buildings by up to a whole
  block.** Convert per block face using the cross streets, or skip the street.
  A Mission-numbered "Howard street" address is never today's Howard Street
  (which ends at 13th) — but it is not that number on South Van Ness either.
- **The OCR is dirty, and it gets worse after 1906.** Expect mangled digits and
  interleaved column text. Read the surrounding lines before trusting a
  reading, and never take a number from OCR alone if the page turns on it.
- **A mention that predates the assessor's `year_property_built` is not proof
  the assessor is wrong** — the building may have been replaced. Record the
  dated fact, name the disagreement in `unknowns`, and don't adjudicate it
  (the same rule as the Corbett Heights photographs).
- **People.** These columns are full of names — householders in want-ads,
  the dead in funeral notices, tenants in fire reports. Per the root
  `AGENTS.md`, take **contractors, architects and named firms**, and leave
  the private householder out however long dead: a name this paper prints in
  passing is not a published record of a notable occupant, and nothing
  survives redacting it but a household at a street number. The root rules'
  affirmative carve-out — always take the notable past occupant — needs a
  source that *covers* the person, which a want-ad does not.
- **Coverage is partial.** `state.json` lists 10 batches / 43,769 pages of a
  much larger archive; `batch-index.json` enumerates what has not been pulled.
- **Verified:** 2026-08-04 (58,620 OCR pages scanned; 8,437 numbered-address
  mentions on streets that have pages, across 2,025 distinct addresses)
- **Verified:** 2026-09-22 (the *Call*'s 1911 Real Estate and Financial
  Section, every Saturday: 96 OCR pages, 633 numbered-address mentions, 135
  findings — 59 resolved (8 by hand, 6 of them through a building name in
  Planning's `name` field), 76 unresolved; 50 published on 48 pages, 18 of
  them seeded, 9 declined. Batch file
  `findings/loc-newspapers/sn85066387-1911-real-estate.json`.)
- **Verified:** 2026-09-23 (the *Call*'s 1912 Real Estate and Financial
  Section, every Saturday with an issue: 131 OCR pages over 50 Saturdays, 761
  numbered-address mentions, 126 findings — 71 resolved (19 by hand, all of them
  corners or building names), 55 unresolved; 58 published on 56 pages, 26
  of them seeded, 13 declined. Batch file
  `findings/loc-newspapers/sn85066387-1912-real-estate.json`.)
- **Verified:** 2026-09-23 (the *Call*'s 1913 real-estate pages, every
  Saturday the batches hold: 32 OCR pages over 22 Saturdays, 186
  numbered-address mentions and 296 corner or architect cues, 59 findings — 25
  resolved (13 by hand), 34 unresolved; 21 published on 21 pages, 5 of them
  seeded, 4 declined. Batch file
  `findings/loc-newspapers/sn85066387-1913-real-estate.json`. Same day, the
  1911 batch's seven corner-located entries (#401): 4 resolved onto 3 parcels
  — 500 Ellis, 1580 Jackson (seeded; the Ellsworth), 1218 Haight (seeded; two
  sales of "No. 1210") — and 3 left unresolved with the parcel checks written
  in.)
- **Verified:** 2026-09-23 (the *Call*'s 1910 Real Estate and Financial
  Section, January–June: 84 OCR pages over 26 Saturdays, 393 numbered-address
  mentions and about 150 architect or corner passages, 172 findings — 76
  resolved (45 by hand), 96 unresolved; 73 published on 68 pages, 28 of them
  seeded, 3 declined as duplicates. Batch file
  `findings/loc-newspapers/sn85066387-1910-real-estate.json`.)
- **Verified:** 2026-09-23 (the *Call*'s 1910 Real Estate and Financial
  Section, July–December: 74 OCR pages over 27 Saturdays, 148 numbered-address
  mentions, 450 findings — 128 resolved (54 by hand with `corner.py`), 322
  unresolved; 125 published on 109 pages, 55 of them seeded, 3 declined (#406).
  Batch file `findings/loc-newspapers/sn85066387-1910-h2-real-estate.json`.)
- **Verified:** 2026-09-24 (the *Call*'s 1910 Real Estate and Financial
  Section re-read for owner-only permits, contracts, loans and building sales,
  #407: 162 OCR pages over 53 Saturdays, 581 lot-size passages located by a
  corner, an offset or a number, 336 of them read as building, contract or
  loan passages, 178 findings not already in either 1910 batch — 49 resolved
  (43 by hand with `corner.py --batch`), 129 unresolved; 46 published on 44
  pages, 29 of them seeded, 3 declined. Batch file
  `findings/loc-newspapers/sn85066387-1910-permits.json`.)
- **Verified:** 2026-09-24 (the *Call*'s 1910 Real Estate and Financial
  Section re-read a third time, for the building-news, permit, contract and
  building-sale entries that give a corner or an offset but **no** lot
  dimension — the counterpart #407 explicitly left out, #412: same 244-page
  span as #407 (the head page and the pages around it for every Saturday of
  1910, from `curiv_jenner`, `curiv_klamath`, `curiv_mecca` and
  `curiv_needles`), scanned by a regex for corner/offset phrases with no
  adjacent lot-size pattern (311 candidate windows) and read by hand. 120
  findings not already in any of the three earlier 1910 batches — 19 resolved
  (all by hand with `corner.py --batch`'s new offset mode, added this run: it
  matches the measured frontage start against the record's offset within 4 ft
  and the roll year within 2 years, for a record with no lot to check against
  area), 101 unresolved — nearly all bare corners with no lot or offset for
  the tool to choose between their parcels, exactly as the issue predicted.
  15 published on 15 pages, 4 of them seeded; 4 declined, all duplicates of
  entries this same source already published (321 Grant Avenue, 3541 18th
  Street twice, and 1221 Masonic Avenue). Same run, the five Presidio Terrace
  tract-lot entries left open from #406
  (`findings/loc-newspapers/sn85066387-1910-h2-real-estate.json`) were
  resolved: Presidio Terrace's original subdivision lot numbers equal today's
  EAS street numbers on the street (lots 7–8 and 33–34 are single parcels EAS
  addresses only at 8 and 34; lots 19, 21 and 32 stand alone), confirmed by
  two of the five already carrying an independently-sourced credit for the
  same building (21 Presidio Terrace's 1910 Burgren credit, 8 Presidio
  Terrace's clubhouse use on the roll) — a tract-lot-to-APN key, not a guess.
  All five resolved and published (2 on existing pages, 2 seeded, 1 — lot 21
  — folded into its page's existing 1910 entry with the new detail the
  newspaper adds). Batch file
  `findings/loc-newspapers/sn85066387-1910-offsets.json`.)
- **Verified:** 2026-09-28 (the *Call*'s daily Building Contracts lists for
  the whole of 1911, from `curiv_betteravia_ver02` and `curiv_angwin_ver02`:
  8,897 OCR pages scanned, 286 page-blocks holding the list, 1,348 contract
  entries read, 1,341 findings after 7 reprints collapsed — 175 resolved (167
  by hand with `corner.py --batch`'s new `dir` mode, 8 on a printed number),
  1,166 unresolved; 152 published on 152 pages, 94 of them seeded, 23
  declined, 19 of them other contracts for a building already carrying one.
  Batch file `findings/loc-newspapers/sn85066387-1911-building-contracts.json`,
  replacing the two-entry sample of 2026-09-27.)
- **Verified:** 2026-10-02 (the *Call*'s daily Building Contracts lists for
  1912, from `curiv_angwin_ver02`, `curiv_calipatria_ver03` and
  `curiv_dardanelle_ver01`: 9,693 OCR pages scanned, 507 page-blocks, 1,388
  contract entries read, 1,302 findings after 73 cut-off fragments and 13
  reprints set aside — 209 resolved (199 by corner, offset and lot, 10 on a
  printed number), 1,093 unresolved; 166 published on 166 pages, 108 of them
  seeded, 43 declined, 35 of them other contracts for a building already
  carrying one. Batch file
  `findings/loc-newspapers/sn85066387-1912-building-contracts.json`.)
- **Verified:** 2026-10-02 (the *Call*'s daily Building Contracts lists for
  1913 as far as the batches hold them, from `curiv_dardanelle_ver01` and
  `curiv_grimes_ver01`: 2,895 OCR pages scanned, 103 page-blocks plus 27
  entries recovered from the spans the trim had dropped, 385 contract entries
  read, 369 findings after 12 reprints and 4 cut-off fragments set aside — 88
  resolved (64 by corner, offset and lot with `corner.py --batch --json`'s new
  side and quadrant check, 17 on a building the record names, 7 on a printed
  number), 281 unresolved; 69 published on 68 pages, 46 of them seeded, 19
  declined, 15 of them other contracts for a building already carrying one.
  Batch file `findings/loc-newspapers/sn85066387-1913-building-contracts.json`.)
- **Verified:** 2026-10-03 (the *Call*'s daily Building Contracts lists for
  the whole of 1910, from `curiv_jenner_ver01`, `curiv_klamath_ver01`,
  `curiv_mecca_ver01` and `curiv_needles_ver01`: 8,437 OCR pages scanned, 300
  page-blocks plus 43 rescued heading blocks, 1,365 contract entries read,
  1,315 findings after 4 reprints, 1 overlapping read and 45 entries already
  in an earlier 1910 batch set aside — 216 resolved (184 by corner, offset and
  lot with `corner.py --batch --json`, 23 on a building the record names, 9 on
  a printed number), 1,099 unresolved; 168 published on 168 pages, 82 of them
  seeded, 48 declined, 43 of them other contracts for a building already
  carrying one. Batch file
  `findings/loc-newspapers/sn85066387-1910-building-contracts.json`.)
- **Verified:** 2026-10-03 (the *Call*'s daily Building Contracts lists for
  the whole of 1909, from `curiv_jenner_ver01`, `curiv_llano_ver01`,
  `curiv_mecca_ver01` and `curiv_needles_ver01`: 7,870 OCR pages scanned, 346
  page-blocks on 233 days, 1,385 candidate segments read, 1,253 contract
  entries, 1,244 findings after 9 reprints (1,119 building contracts, 121
  alterations, 4 architect credits) — 284 resolved (230 by corner, offset and
  lot with `corner.py --batch --json`, 53 on a building the record names, 1 on
  a printed number), 960 unresolved; 229 published on 228 pages, 124 of them
  seeded, 55 declined as other contracts for a building already carrying one.
  Batch file `findings/loc-newspapers/sn85066387-1909-building-contracts.json`.)
- **Verified:** 2026-10-04 (the *Call*'s daily Building Contracts lists for
  the whole of 1908, from `curiv_indio`, `curiv_jenner_ver01` and
  `curiv_llano_ver01`: 7,636 OCR pages scanned, 403 page-blocks on 299 days,
  2,345 candidate segments read, 296 of them not entries, 2,209 contract
  entries, 2,204 findings after 5 reprints (2,071 building contracts, 133
  alterations) — 528 resolved (437 by corner, offset and lot with
  `corner.py --batch --json`, 91 on a building the record names), 1,676
  unresolved; 392 published on 392 pages, 239 of them seeded, 136 declined (134
  further contracts for a building already carrying one, 2 contradicting a
  1909 contract already on the page). Batch file
  `findings/loc-newspapers/sn85066387-1908-building-contracts.json`.)
- **Verified:** 2026-10-04 (the *Call*'s daily Building Contracts lists for
  the whole of 1907, from `curiv_hercules_ver01`, `curiv_indio_ver01` and
  `curiv_mecca_ver01`: 7,417 OCR pages scanned, 567 page-blocks on 317 days,
  2,523 candidate segments read, 616 of them not entries, 1,907 contract
  entries and 50 run-on entries inside them, 1,957 findings (1,855 building
  contracts, 102 alterations). 298 resolved: 274 by lot, offset and corner
  with `corner.py --batch --json`, 24 on a building the record names. 1,659
  unresolved. 242 published on 242 pages, 118 of them seeded. 56 declined: 55
  further contracts for a building already carrying one, 1 contradicting a
  1908 contract already on the page. Batch file
  `findings/loc-newspapers/sn85066387-1907-building-contracts.json`.)
- **Verified:** 2026-11-10 (#556, the findings the old condominium rule held
  back, re-resolved now that a condominium is paged as a building. Three
  move: 673 Kansas, a 1907 building of two units, seeded and carrying its
  1911 basement-flat contract; 2337 Mission, the Excelsior Hall of 1910, and
  172 Carl, a 1913 cottage turned into flats, both resolved and declined,
  because the roll gives no year for the first and 1952 for the second.
  **Check the seeder's proposed lots against sf-parcels' `mapblklot`:** at
  673 Kansas it proposed four lots, 041 to 044, where 043 and 044 are 675 and
  675A Kansas, a separate condominium next door built the same year.)
- **Coverage:** 1890s and 1900s years scanned in August 2026 for mentions only
  (above); **1910 Real Estate and Financial Section read in full, three
  times over** — numbered/architect/corner entries (#three 1910 batches),
  owner-only lot-bearing corner/offset entries (#407), and owner-only
  corner/offset entries with no lot (#412); nothing from this section's
  building-news, permit, contract and building-sale columns is known to
  remain unread. **1911 and 1912 Real Estate and Financial Sections read in
  full** (1912 lacks 21 and 28 December, which no batch holds); **1913 read
  as far as the batches hold it** (1–15 February, 16 July–8 December); 1913's
  other months are in no batch on the bulk route. Then the unscanned
  1897–1899 and 1903–1904 years. The daily Building Contracts lists are **read
  for 1906 (April–December), 1907, 1908, 1909, 1910, 1911, 1912 and 1913** —
  1913 now in full except 9–31 December, since `curiv_elderwood_ver02` turned
  out to hold 16 December 1912 – 15 July 1913 (read 2026-10-05) beside
  `dardanelle`'s 1–15 February and `grimes`'s 16 July–8 December. Both gaps the
  last pass named were mapped on 2026-10-06: **January–March 1906 survives as
  one issue, 25 March 1906, inside `jenner`**, and **9–31 December 1913 is in
  no batch at all** (see the table). **The 25 March 1906 issue is read** (2026-11-02; a Sunday,
  so no contracts list — its real-estate column instead). **The 1908 lists' corner placements are re-tested**
  (2026-11-03, `corner.py --retest`: 30 retracted, see the 1908 section); 1499 Sutter's 1907 placement
  stands (the parcel shapes put 0689012 at block 0689's NW corner, the SE corner of Sutter and Gough,
  and its 137:6 square lot matches exactly — the doubt came from the crossing estimate, 120 ft off);
  the Union Trust building is placed as demolished (see the 1907 section). **The 1907 lists' corner
  placements are re-tested** (2026-11-04: 11 retracted, 3 re-placed, see the 1907 section). **The 1909 lists'
  corner placements are re-tested** (2026-11-05: 7 retracted, 1 re-placed, see the 1909 section). **The 1910
  lists' corner placements are re-tested** (2026-11-06: 6 retracted, 2 re-placed, see the 1910 section). **The 1910 January–June real-estate
  batch's placements are re-tested** (2026-11-07: 35 ok, 6 by name, none off a page — once its fields were filled; see the 1910 section; re-tested again 2026-11-08 with the new offset and reach checks: 40 ok or kept). **The 1910 July–December real-estate batch's placements are re-tested** (2026-11-09: 35 ok, 2 retracted, 2 kept by name; see the second-half 1910 cautions), and 1908's 651 5th Avenue and 243 7th Avenue are re-read and retracted. **The 1910 permits
  batch's placements are re-tested** (2026-11-10: 41 ok after 1 retracted and 1 moved; see "The 1910
  permits re-read"). **The 1910 `offsets` file and the 1911, 1912 and 1913 batches are re-tested**
  (2026-11-19: 572 placements, 9 retracted, 2 re-placed, 2 kept; see the Verified line). **Next:** the 1907–1913 lists'
  refused single candidates, re-read against the Sanborn sheets where a
  parcel was re-cut. The rest of the 1911, 1912 and 1913 paper —
  the fires and the building-permit lists — was sized on 2026-10-06 against
  January–August 1911 (`betteravia`, 5,901 pages) and is **not worth a run**:
  the 1911 *Call* prints **no daily permit list** (permits appear only as the
  weekly total in the Saturday section, already read), and **no Fire Alarms
  column**; fires are news stories, and a scan for a numbered address within
  400 characters of three fire words found 91 hits on 71 pages, most of them
  Oakland, Berkeley, Alameda or out of state, and nearly all built around a
  named occupant or victim.
