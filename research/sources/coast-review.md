# coast-review — *The Coast Review*, San Francisco's insurance monthly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `coast-review-<issue YYYY-MM or volume year>`, e.g. `coast-review-1913-08`.
>
> - **Kind:** insurance trade monthly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — one 3-4 MB OCR file per year, reachable only item by item; nothing indexes a building in it.
> - **Coverage:** 1906-1921 (16 volumes) swept for insurance offices moving into San Francisco buildings; 1871-1905 unread.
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
  `coastreview981921sanf`. Download
  `https://archive.org/download/<id>/<id>_djvu.txt`; cite
  `https://archive.org/details/<id>`.
- **How to get at it:** `/mnt/project-files/coast-review/sweep.py` takes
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
