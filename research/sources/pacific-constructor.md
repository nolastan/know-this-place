# pacific-constructor — *Pacific Constructor*, San Francisco construction weekly 1932-39 (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `pacific-constructor-<YYYY-MM of the first report>`, e.g. `pacific-constructor-1935-07`.
>
> - **Kind:** construction trade weekly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — 7 to 15 MB of OCR per volume, item by item; nothing indexes an address in it.
> - **Coverage:** vols. 15-21 (late 1931 to early 1939), all 7 SFPL items extracted; numbered addresses placed; corner and offset locations not yet placed.
> - **Local corpus:** `research/corpora/pacific-constructor/` (IA `_djvu.txt`, one file per volume)

> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** *Pacific Constructor* (Stark-Rath Printing and Publishing Co.,
  547 Mission Street), the weekly "with which is consolidated Building and
  Engineering News" — the continuation of `building-engineering-news`, whose
  last volume ends in January 1932. It covers the whole West Coast; the San
  Francisco part is a stream of project headlines in the B&EN manner:
  "Contract Awarded. ALTERATIONS Cost, $2000 SAN FRANCISCO. No. 879 O'Farrell
  Street. … Owner — … Architect — … Contractor — …". A project is reported
  several times as it moves from plans to bids to contracts and sub-contracts.
  Public works bids (city, Army, Harbor Commission) are interleaved and are
  mostly not building facts.
- **Where:** Internet Archive, SFPL collection: `pacificconstruct1532asso`
  (vol. 15, 1931-32, partial), `pacificconstruct1633asso` (1933),
  `pacificconstruct1734asso` (1934), `pacificconstruct1835asso` (1935),
  `pacificconstruct1936asso` (1936), `pacificconstruct2037asso` (1937),
  `pacificconstruct2139asso` (1938). Download
  `https://archive.org/download/<id>/<id>_djvu.txt`; cite
  `https://archive.org/details/<id>`.
- **How to get at it:** `/mnt/project-files/pacific-constructor/extract.py`
  takes every "Cost, $… SAN FRANCISCO." headline with its fields, dated by
  the page-header date line (a date alone on a line); `build.py` groups the
  reports that give a street number into one draft finding per address for
  `resolve_eas.py fetch/apply`; descriptions are then written by hand
  (`descs.py`) and `curate.py` publishes them.
- **What is actually usable:** architect, contractor and engineer for
  alterations, additions and new buildings, with the work described ("Alterations
  and additions to cafe", "Ten-story reinforced concrete office building …
  terra cotta facing"), and the firm or institution that owned the building.
- **Cautions:**
  - Owners who are people are left out and cut from `raw.text`; "Owner and
    Builder" individuals likewise. Firms, institutions and the city are named.
  - OCR costs gain and lose digits: give a cost only where two reports agree.
  - About 85% of reports give a corner or an offset ("E Twentieth Ave. 115 N
    Ocean Avenue"), not a number; they need `corner.py`.
  - Many projects also appear in *The Architect and Engineer* (read in full
    as `architect-engineer-california`): check the page for the same project
    before publishing.
  - Drop alterations to buildings the roll dates after the report: the
    building altered is gone.
- **Citation label:** "Pacific Constructor, July 1935" with the item URL; the
  locator gives the first report's date and how many reports there were.

- **Verified:** 2026-11-29 (7 volumes: 4,663 SF reports → 772 with a number
  → 590 addresses → 384 placed, 262 on pages → 51 published on 51 pages,
  after dropping 10 already on pages from The Architect and Engineer. They
  include W. D. Peugh's ten-storey 417 Montgomery (1935), the Weinstein Co.
  store at 1041 Market by Hyman & Appleton (1933), Miller & Pflueger at the
  Bal Tabarin and the Frank Nolan Drayage Co., Julia Morgan's two jobs at
  300 Page and 2423 Polk, Wurster, Gutterson and Kelham residence work, and
  the SPCA's animal hospital by D. D. Stone.)
