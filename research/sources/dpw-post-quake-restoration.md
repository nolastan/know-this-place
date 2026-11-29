# dpw-post-quake-restoration — DPW status report on repairing city buildings after Loma Prieta (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `dpw-post-quake-restoration-1990`.
>
> - **Kind:** city department status report (scanned, Internet Archive OCR) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high — one scanned report in the SFPL collection; the per-building damage it records is not online anywhere else.
> - **Coverage:** the whole report, 163 line items, read.
> - **Local corpus:** `research/corpora/dpw-post-quake-restoration/` (IA `_djvu.txt`)

- **What:** *Post-Quake Restoration of General Fund City Buildings*, the
  Department of Public Works Bureau of Architecture's status report of
  15 April 1990 (pages printed into May). One sheet per city building:
  site address, building name, the damage found after the 17 October 1989
  Loma Prieta earthquake, and a dated log of FEMA damage survey reports
  (DSRs), payments and the Bureau's revised project cost estimates. Libraries,
  fire and police stations, hospitals, the War Memorial, City Hall, garages.
- **Item:** `postquakerestor1519sanf_1`. Download
  `https://archive.org/download/postquakerestor1519sanf_1/postquakerestor1519sanf_1_djvu.txt`.
- **Method:** `/mnt/project-files/post-quake-restoration/parse.py` splits the
  text on "LINE ITEM NO." and pulls site, name, damage and the estimates;
  `curate.py` holds the hand-written descriptions. Kept: buildings with a
  page, a damage description and repairs estimated at $10,000 or more.
- **Cautions:** a sheet can run over a printed page, so do not cut at the
  page header. The "total damage estimate" lines are the city's requests to
  FEMA, and a building with several DSRs has several running totals; quote
  only the item's latest Bureau project estimate, and none where the sheet
  mixes many DSRs with conflicting estimates (Laguna Honda, the Legion of
  Honor). Each sheet names the Bureau's architect and the client department's
  contact; these are city staff, left out of descriptions and raw text.
- **Left:** sheets under $10,000 or reporting no damage; buildings with no
  page — Fire Station 1 (416 Jessie), SFFD headquarters (260 Golden Gate),
  St. Mary's Square Garage (433 Kearny), the Sunset and Marina branch
  libraries, the old Academy of Sciences' Cowell Hall (demolished).
- **Verified:** 2026-11-29 (31 facts on 30 pages: City Hall's $20 million
  repair estimate, the Opera House and Veterans Building at $3.2 and
  $3.5 million, the Main Library's severely damaged north wing, branch
  libraries closed pending engineering studies, fire and police stations.)
