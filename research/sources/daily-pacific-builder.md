# daily-pacific-builder — *Daily Pacific Builder* (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id `daily-pacific-builder`.
>
> - **Kind:** newspaper page images · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — see the register for what that rates.
> - **Coverage:** read from 23 May 1945 to 18 July 1947 (four volumes, 350 issues): 1,009 facts on 903 pages (377 seeded), 2,046 held for a page. Unread: the eight 1907–1912 volumes. See the `Verified:` line.
> - **Local corpus:** `research/corpora/daily-pacific-builder/`
> - **Claimed:** nothing at present; the 1907–1912 volumes are unclaimed. The placed-and-held rows are **not** claimed: they stay logged and unpublished until another fact gives the parcel a page, and whoever seeds that page takes them up (`check.py --held <manifest>`; [AGENTS.md](../AGENTS.md#facts-held-for-a-page)).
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
  `building-industrial-news/`.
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
- **Verified:** 2026-11-27 (1945 volume: read 1,250 applications, 1,871 building rows, resolved 325, published 325 on 308 pages. January to March 1946: read 925 applications, 1,390 building rows, resolved 301, published 301 on 281 pages. April to December 1946: read 485 applications, 977 building rows, resolved 143, published 143 on 136 pages. January to July 1947: read 983 applications, 1,467 building rows, resolved 237, published 237 on 228 pages. Learned: read the
  permit columns from the image, not the OCR; two sheets re-read after the
  transcript was finished, 25 permits, agreed with it on every location,
  name and cost; the page's owner column sometimes names a person whose firm
  is the builder, so a firm that is owner and builder is published as the
  builder only; from February 1946 the granted list a few days later is a
  free second reading of a doubtful application.)
