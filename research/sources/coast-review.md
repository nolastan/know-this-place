# coast-review — *The Coast Review*, San Francisco's insurance monthly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `coast-review-<issue YYYY-MM or volume year>`, e.g. `coast-review-1913-08`.
>
> - **Kind:** insurance trade monthly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high — one 3-4 MB OCR file per year, reachable only item by item; nothing indexes a building in it.
> - **Coverage:** every scanned volume read: 1906-1921 (16 volumes) swept for insurance offices moving into San Francisco buildings; 1873-1905 (31 volumes) swept for the buildings that stood before the fire and still stand. Nothing left to mine at this grain.
> - **Local corpus:** `research/corpora/coast-review/` (IA `_djvu.txt`, one file per volume)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** *The Coast Review*, a monthly insurance journal published in San
  Francisco from 1871 (a weekly "Coast Review Extra" ran beside it). It
  covers fire, marine, life and casualty insurance on the Pacific Coast. For
  buildings, the useful part is the news columns ("Chips", "San Francisco
  Notes", "Moved", "New Offices"). After the 1906 fire they tracked every
  company's Pacific department and general agency back into the rebuilt
  insurance district on California, Sansome, Pine and Montgomery streets:
  which floor of which new building, and when. They also report the
  companies' own buildings (Royal Insurance, Liverpool & London & Globe,
  Fireman's Fund, Metropolitan Life, California Insurance Co.).
- **Where:** Internet Archive, SFPL collection `sanfranciscopubliclibrary`,
  items `coastreview<vol><year>…sanf`, 1873-1921 (about 47 items). The
  1906-1921 run: `coastreview6919067006sanf`, `coastreview7119077217sanf`,
  `coastreview7319087408sanf`, `coastreview7519097909sanf`,
  `coastreview7819101910sanf`, `coastreview8019118111sanf`,
  `coastreview8219128312sanf`, `coastreview8419138913sanf`,
  `coastreview8619148714sanf`, `coastreview881915sanf`,
  `coastreview8919169016sanf`, `coastreview911917sanf`,
  `coastreview941918sanf`, `coastreview951919sanf`, `coastreview961920sanf`,
  `coastreview981921sanf`. The pre-fire run (31 items, 1873-1905; no scans
  for 1880-81, 1890 or 1897): `coastreview2187231873sanf`,
  `coastreview2187251874sanf`, `coastreview61874sanf`,
  `coastreview718741875sanf`, `coastreview8187591876sanf`,
  `coastreview876111877sanf`, `coastreview121877sanf`, `coastreview1878sanf`,
  `coastreview141879sanf`, `coastreview171882sanf` … `coastreview231888sanf`
  (one per year), `coastreview381889sanf`, `coastreview421891sanf`,
  `coastreview431841892sanf`, `coastreview451891893sanf`,
  `coastreview461894894sanf`, `coastreview491895sanf`, `coastreview501896sanf`,
  `coastreview531841898sanf`, `coastreview551891899sanf`,
  `coastreview571901900sanf`, `coastreview5919011901sanf`,
  `coastreview6119026202sanf`, `coastreview6319031903sanf`,
  `coastreview65190466sanf`, `coastreview6719056905sanf`. The digits in an id
  are not its year: `coastreview451891893sanf` is 1893, and the list comes from
  `advancedsearch.php?q=identifier:coastreview*`. Download
  `https://archive.org/download/<id>/<id>_djvu.txt`; cite
  `https://archive.org/details/<id>`.
- **How to get at it:** the pre-fire sweep is committed in
  `research/tools/coast_review/` (`join.py`, `sweep.py`, `ctx.py`; usage in
  `sweep.py`'s docstring): it takes every sentence naming a downtown building
  that stood before 1906, drops repeated advertisements, and `ctx.py` prints a
  hit's context with the issue headers on either side. The 1906-1921 run's
  `/mnt/project-files/coast-review/sweep.py` was never committed and is gone; it took
  every sentence with a move or occupancy verb ("moved to", "new offices",
  "now occupies", "has leased") and an address, a named building or a
  corner, drops other cities, and dates it by the nearest preceding issue
  header. Read the sentences by hand, then place them by building name or
  exact address against the page and the roll year; `curate.py` writes the
  findings and the page entries.
- **What is actually usable:** One fact per company per building: "The
  Pacific department of the Connecticut Fire Insurance Company moved into
  new offices in the new Insurance Exchange Building" (August 1913). Also the
  companies' own buildings: plans, openings, sales (the Insurance Building
  at 311 California sold to the Robert Dollar Co., 1919).
- **Cautions:**
  - Issue headers read "Vol. 71 July, 1907" (1906-08) or "Established 1871
    August, 1913"; the yearly index lines ("INDEX June, 1909") also match a
    date pattern and point back to other years, so a fact dated only by an
    index line is dated to the volume's year.
  - Most of the buildings the companies moved into in 1906-1915 have since
    been demolished, and many Sansome, Pine and California street numbers
    of the time are gone. Placing a number needs the roll year to agree.
  - Managers, agents and brokers are people and are left out. Firms named
    for people (H. M. Newhall & Co., Lloyd & Robertson) are firms and are
    named.
  - The monthly "Coast Fire Losses" tables give town, type of risk and the
    companies' losses but no street address; they are not usable for pages.
  - **Before 1906 the useful sentences are about the few buildings that
    survived the fire** — the Mills, Chronicle, Call (Claus Spreckels),
    Hayward/Kohl, the 1903-04 Merchants Exchange, the 1904 James Flood and
    the Rialto. Everything else the companies occupied burned, so numbered
    addresses were not swept.
  - **Same name, different building.** The "Flood building on Market street"
    of 1891-94 is not the 1904 James Flood Building; the "Spreckels Bldg" at
    307-411 California is not the Claus Spreckels (Call) Building; the
    Merchants' Exchange of 1866-1902 ("13 Merchants' Exchange", 423-435
    California) was razed in 1903 for the present one. The Crossley Building
    of 1902-05 at Mission and New Montgomery predates the 1907 building now
    called that, and its offices are held.
  - **Dating:** each issue opens with a "MONTH, YYYY" cover line (1894-95:
    "Vol. 47. March, 1894"), but some covers are not in the OCR (1893 has no
    April, May or July; 1901 no January, February or May). A hit whose next
    legible header is not the following month is dated to the year. In the
    1904 volume each cover is followed by the previous month's name in an
    advertisement; the page numbers ("The Coast Review 685") settle it.
  - **Advertisements** name a company's office every month (the National
    Fire of Hartford and the Metropolitan Life's Pacific Coast head office in
    the Hayward Building, 1902-05; the Union Mutual, Fidelity Mutual and
    Pacific Surety in the Mills Building) and are not taken: news sentences
    only.
- **Citation label:** "Coast Review, August 1913" (or "Coast Review, 1910"
  for a volume-year date) with the item URL.

- **Verified:** 2026-11-29 (1906-1921, 16 volumes: 233 sentences → 21
  findings, 20 published on 15 pages, 1 held (the California Insurance
  Company's 550 Sacramento). They include the Newhall Building's opening
  (1910) and Battery Street extension (1918), the Royal Insurance Building's
  plans (1907), the Bank of California's new building (1908), the Security
  Building at 343 Sansome, the Metropolitan Life's Stockton Street building,
  the Insurance Exchange (1913) and the Federal Reserve's 1919 plans.
  Learned: the post-fire moves cluster in 1906-1910 and most went to
  buildings that are gone.)
- **Verified:** 2026-12-17 (1873-1905, 31 volumes: 866 sentences naming a
  surviving building, 331 read by hand once repeated advertisements were
  dropped → 30 findings, 29 published on 7 pages, 1 held (the Crossley
  Building, 1904). They are the move-ins that filled the Mills Building
  (1892-99), the Merchants Exchange (1904-05) and the James Flood Building
  (1905); the Merchants Exchange's 1901 plans and the 1903 razing of its 1866
  building; the National and Springfield companies taking the Kohl (formerly
  Hayward) Building's California Street front (1904); fires in the Call
  Building's restaurant (1904) and the unfinished Rialto (1903). Learned: the
  pre-fire yield is set by survival, not by the source, and the scripts of the
  first run were never committed.)
