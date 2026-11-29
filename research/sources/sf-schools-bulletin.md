# sf-schools-bulletin — *San Francisco Public Schools Bulletin*, the superintendent's weekly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-schools-bulletin-<issue YYYY-MM-DD>`, e.g. `sf-schools-bulletin-1940-11-12`.
>
> - **Kind:** school district weekly (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — one OCR file per one or two school years, item by item; nothing indexes a school building in it.
> - **Coverage:** 1930-1967 (25 items) swept for dedications, ground-breakings and openings of school buildings.
> - **Local corpus:** `research/corpora/sf-schools-bulletin/` (IA `_djvu.txt`, one file per item)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The *San Francisco Public Schools Bulletin*, published each
  Monday of the school year by the superintendent's office (135 Van Ness
  Avenue) for principals and teachers. Most of it is notices, vacancies and
  calendars. For buildings it announces and reports every dedication,
  ground-breaking and opening of a school or school addition, usually with
  the streets, the cost, the bond issue and sometimes the architect: the PWA
  schools of 1934-41, the 1948 bond schools of the early 1950s and the 1956
  bond schools of 1957-63.
- **Where:** Internet Archive, SFPL collection, items
  `sanfranciscopubl11930sanf`, `sanfrancisco219301931sanf` …
  `sanfrancisco919371938sanf`, `sanfrancisc1019381939sanf` …
  `sanfrancisc1219401941sanf`, `sanfranci131419411943sanf` …
  `sanfranci3536196365sanf`, `sanfrancil3738196567sanf`. Download
  `https://archive.org/download/<id>/<id>_djvu.txt`; cite
  `https://archive.org/details/<id>`.
- **How to get at it:** `/mnt/project-files/sf-schools-bulletin/sweep.py`
  takes sentences with a building verb (dedicated, ground-breaking, new
  building, completed, moved into) and a school name, dated by the nearest
  masthead or running head; `ctx.py` prints an item's context by sweep
  index; `curate.py` writes the findings and page entries from hand-read
  facts.
- **What is actually usable:** The dedication or ground-breaking date of a
  school building or addition (auditorium, gymnasium, kindergarten unit,
  athletic field), with cost and bond issue; the move-in date of new
  schools; occasionally fires and rebuildings (Jefferson, 1959-63).
- **Cautions:**
  - Many items are announcements ("will be dedicated next Sunday"); date
    the fact to the event, and prefer a later issue's report where there is
    one. The Marina auditorium's April 1940 dedication was conditional and
    was not confirmed.
  - Running heads vary ("San Francisco Public Schools Bulletin April 22,
    1963", "Vol. 30, No. 33 … May 4, 1959", "© MAY 28, 1956"); a few issues
    carry only the volume and number, so check the date from the weekday of
    the event.
  - Teachers, principals, parents and pupils are named throughout and are
    left out. School namesakes and dedication speakers who are public
    figures (Herbert Hoover, Judge William Denman) are named where the fact
    is about them.
  - Several schools of the period have no page or sit on more than one
    parcel today (Hearst, Hillcrest, Jedediah Smith, Pelton, the new Lowell);
    their facts are listed in the findings file's coverage note.
- **Citation label:** "San Francisco Public Schools Bulletin, November 12,
  1940" with the item URL.

- **Verified:** 2026-11-29 (1930-1967, 25 items: 322 sentences → 33
  findings, 30 published on 20 pages, 3 held (Herbert Hoover JHS 1956,
  Presidio JHS 1930, the Daniel Webster auditorium 1936). They include the
  1938 Lowell gymnasium at Hayes and Masonic, Drew Field at Mission High
  (1939), George Washington High's ground-breaking (1934) and its 1940
  auditorium, City College's ground-breaking (1937), dedication (1940),
  Cloud Hall (1954) and Arts Building (1961), and the 1956-bond schools:
  Burbank, Woodrow Wilson, Jose Ortega, Longfellow, Clarendon, Golden Gate.
  Learned: the dedications cluster in American Education Week (November)
  and Public Schools Week (late April), so those issues are where to look.)
