# sf-housing-inventory — *Changes in the San Francisco Housing Inventory*, SF Planning (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by per-report ids `sf-housing-inventory-<report year>`.
>
> - **Kind:** PDF report (scanned annual series) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — see the register for what that rates.
> - **Coverage:** projects completed 1982-1998 read from the 1983-84 through 1998 reports: 152 findings, 115 placed, 42 published on 42 pages, 26 declined, 47 held for a page
> - **Local corpus:** `research/corpora/sf-housing-inventory/`
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The Department of City Planning's annual report on housing
  production, 1960 to date, bound by SFPL into multi-year volumes and scanned
  by the Internet Archive. From the mid-1980s each report names the major
  residential projects completed that year: first in prose (1983-84 to 1987),
  then from 1988 as **List 1** (later Lists 1A market-rate and 1B affordable):
  project name, address, year completed, total units, lower-income units, unit
  mix, tenure, sponsor and initial rent or sale price. Lists 1A/1B are
  cumulative over four or five years, so one report covers several years'
  completions. Lists 2-5 (authorized, under construction, under review,
  affordable pipeline) describe projects that are not yet buildings and are
  not taken. **List 5A** (from 1997) lists live/work projects completed since
  1987 with block and lot.
- **Where:** Internet Archive, `collection:sanfranciscopubliclibrary`. Volumes:
  `changesinsanfran1960sanf` (1960-70), `…1971sanf` (1971-75), `…1976sanf`
  (1976-80) — statistics only, no addresses; `changesinsanfran1981sanf`
  (1981-87); `changesinsanfran1988sanf` (1988-91); `changesinhousing1992sanf`
  (1992-96); `housinginventory1997sanf` (1997-2000); `housinginventory2001sanf`
  (2004 only); `housinginventory2005sanf` … `2014sanf` (no 2010). Cite the leaf:
  `https://archive.org/details/<item>/page/n<leaf-1>`. Reports from about 2005
  are also on sfplanning.org as PDFs, which makes them less search-invisible.
- **How to get at it:** the scans' `_djvu.txt` is fine for prose, useless for
  the lists — most lists were printed **landscape**, and IA's OCR reads them
  sideways into noise, so a plain grep finds no addresses there and the series
  looks statistical (that is why the 2026-11-30 SFPL sweep passed it over).
  `research/tools/sf-housing-inventory/rows.py` rebuilds rows from `_djvu.xml`
  coordinates (good for the 2005+ born-digital reports); `ocr_page.py` fetches a
  page image, finds which way is up and re-OCRs it with tesseract
  (`apt-get install tesseract-ocr`; downscale to 60%, `OMP_THREAD_LIMIT=1`, or a
  page takes a minute). **Even re-OCR drops table cells** (1550 Sutter's 169
  units came back blank), so every row was transcribed from the page image, and
  the OCR used only to find the pages. `build_findings.py` holds the
  transcription and writes the findings; `publish.py` records the decisions and
  writes the pages.
- **What is actually usable:** the completed-project rows. Example, 1991 report
  List 1 p. 37: "2. Plaza West 1123 Pierce Street | 1991 | 203 | 203 | 78 2 Bed
  114 3 Bed 11 4 Bed | Rental | $350 to $500 | San Francisco Housing Authority
  low income family rental units".
- **Cautions:**
  - **The affordable projects are already on the pages.** The MOHCD portfolio
    (`sf-mohcd-affordable-portfolio`) dates nearly every nonprofit completion to
    the month; 16 of this run's placements repeated one and were declined. The
    wording overlap scan does not catch these: compare against any completion
    entry within two years. What this source adds is the market-rate side —
    condominiums, live/work lofts, rentals, with their first prices.
  - **Its years disagree with MOHCD by a year or so** (Del Carlo Court 1992 v.
    December 1993; Plaza del Sol 1994 v. August 1995): Planning counted
    certificates of completion, MOHCD occupancy. Not adjudicated.
  - **Many projects are located by corner or name only** (Fillmore Center,
    Bayside Village, Rincon Center, Delancey Street, South Beach, Candlestick
    View): unresolved. **Many addresses are numbers EAS no longer holds** for a
    condominium tower (1700 Van Ness, 1755 Geary, 1123 Pierce, 427 O'Farrell):
    unresolved, not guessed.
  - **Hills Plaza is printed "350 Steward Street"** (Steuart); EAS has no 350
    Steuart either. Army Street is now Cesar Chavez.
  - **A condominium project at a corner can join a page about another building
    on the block** (1200 Van Ness → the 1911 showroom). Read the roll year in
    the resolver's method against the completion year for every placement.
- **People:** sponsors are often firms or nonprofits (named) and sometimes
  private individual developers (left out at transcription; the raw text says
  `[individual]`). No residents.
- **Citation label:** "San Francisco Planning Department, 1997 Housing
  Inventory (June 1998), Lists 1A and 1B", with the page and scan leaf in the
  locator.
- **Coverage:** read — the 1983-84, 1985, 1986, 1987 reports' prose (vol.
  1981-87); List 1 of the 1988-1991 reports (the 1991 list, which repeats the
  others, transcribed); the 1993-94 report's Lists 1A/1B (1990-94); the 1997 and
  1998 reports' Lists 1A/1B (1990-98). **Not read:** the 1999 and 2000 reports'
  Lists 1A/1B (vol. 1997-2000 leaves 215-222, 294-302: ruled tables, read from
  the images); List 5A live/work completions 1987-1999 (leaves 157-159,
  236-237); the 2001-2014 reports (born-digital, `rows.py` reads them cleanly).
- **Verified:** 2026-12-27 (first run, promoted from the SFPL sweep: 7 reports'
  completion lists read, 152 projects found, 115 placed, 42 published on 42
  pages, 26 declined (repeats, bare unit counts, another building), 47 held for a page, 37
  unresolved. Learned: landscape tables in IA scans read as noise in
  `_djvu.txt`, so a title-and-grep sweep calls a list-heavy report
  statistical; re-OCR the image before judging.)
