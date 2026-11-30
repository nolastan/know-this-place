# outside-lands — Western Neighborhoods Project's quarterly, *Outside Lands* / *SF West History* (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `outside-lands-<volume>-<number>`, e.g. `outside-lands-22-1`.
>
> - **Kind:** local-history magazine (born-digital PDFs) · **Tier:** secondary · **Status:** done
> - **Search-invisibility:** medium-high — the PDFs are posted but their text is not indexed article by article; the features rest on newspapers, directories and family papers.
> - **Coverage:** all 45 posted issues read for building facts: *SF West History* vol. 10 no. 4 to vol. 12 no. 4 (2014-2016), *Outside Lands* vol. 13 no. 1 to vol. 22 no. 1 (2017 to Jan–Mar 2026).
> - **Local corpus:** `research/corpora/outside-lands/` (pdftotext, one file per issue; gitignored)

- **What:** the Western Neighborhoods Project's members' magazine about the
  Richmond, Sunset and the rest of the west side: a "Where in West S.F.?"
  mystery photo answered each issue (often one building, with its opening
  date and later history), long features on schools, theatres and
  developers, oral histories, and "The Last Word" photo essay.
- **Where:** `https://www.outsidelands.org/publications/` lists every PDF
  (`outsidelands<vol>.<no>.pdf`, `sfwesthistory<vol>.<no>.pdf`). In 2026-08 a
  plain fetch was refused; on 2026-11-29 a fetch with a browser user agent
  worked. robots.txt disallows only the message-board admin paths.
- **Method:** `pdftotext` (not `-layout`), then
  `research/tools/ocr_mentions.py extract --rescue` with the west-side
  streets as `--untyped` (213 windows, 52 on a page), plus a sweep of
  sentences with building verbs (opened, designed by, built in, demolished).
  Curated by hand in `/mnt/project-files/outside-lands/curate.py`.
- **Cautions:** the PDFs are laid out in columns and pdftotext interleaves
  them, so a sentence can be split by a caption or the next column; anchor
  raw text on a phrase and read the paragraph around it. Oral histories name
  private residents and their homes: leave them out. Event listings repeat
  venue addresses every issue (Roosevelt Middle School, the Old Mint,
  libraries) and say nothing about the buildings.
- **Left:** single-house features with no page (the Heilmann, Boehm and
  Koenig houses on the Inner Richmond avenues, vol. 13 no. 2; Harold
  Stoner's Beachmont Drive houses, vol. 15 no. 2); places gone without a
  page (Ocean Terrace, the Sutro Heights gates, the ice rink at 48th and
  Kirkham, Playland).
- **Verified:** 2026-11-29 (24 facts on 12 pages: La Avanzada, Adolph G.
  Sutro's Harold Stoner house on the Sutro Tower site, sold to ABC in 1948
  and demolished in 1974; the Parkside Theater's 1928 opening, 1965 Fox
  remodel and condominium conversion; the Ocean Park Motel, the city's first,
  1937; Fernando Nelson's own house at 2701 Lincoln Way; the Olympic Club's
  1893 Henry Schulze clubhouse; Argonne School's 1971 closing and rebuilding.)
