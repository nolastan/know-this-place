# sf-art-survey-1975 — Art Commission, *A Survey of Art Work in the City and County of San Francisco* (1975) (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-art-survey-1975`.
>
> - **Kind:** catalogue of public and private art works (Internet Archive OCR, SFPL) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** high — 250 KB of OCR in one item, `surveyofartworki1975snip`.
> - **Coverage:** every section placed: works in or on buildings (100-123, 301-403, 701-810), the churches (501-550) and the park monuments (200-255, on place pages).
> - **Local corpus:** `research/corpora/sf-art-survey-1975/`

- **What:** the Art Commission's survey, first issued in 1953 and reissued
  for the Bicentennial in 1975 by Martin Snipper, with works installed since
  1953 added. 337 numbered entries in four sections: public memorials and
  monuments (parks and squares), art in public buildings, liturgical art in
  churches, art in private buildings. Each entry gives title, medium, size and
  description, artist, acquisition (year, commission) and location in 1975.
- **How to get at it:** `/mnt/project-files/sf-art-survey-1975/`: `parse.py`
  splits the OCR into entries; `addr.py` holds my placement of each building
  by street address; `draft.py` builds each description from the entry's own
  fields; `curate.py` places by hand, declines works the page already
  records (artist named on the page), holds works on parcels with no page,
  and publishes.
- **What is actually usable:** the work, its artist, medium, size and year,
  and where it was in 1975. The timeline date is the work's placement or
  creation year when that is not before the building's roll year; otherwise
  1975.
- **Cautions:**
  - The acquisition line often names donors and heirs: where it does, only
    the year is kept ("Dated 1973").
  - The church section has a different layout (church name, then works A,
    B, C): `churches.py` splits it, one finding per lettered work, and drops
    sentences that name donors or give the artist's biography. OCR runs
    two entries together in places ("5 36." for Grace Cathedral).
  - Works move: Valencia Gardens' sculptures are framed as site history.
- **Citation label:** "Art Commission, A Survey of Art Work in the City and
  County of San Francisco (1975), no. 312" with the item URL.

- **Verified:** 2026-11-30 (207 building entries drafted: 118 published on
  77 pages, 61 declined as already on the page, 28 unplaced or held: Beach
  Chalet, Embarcadero Center 1, Alcoa Building plaza, KRON-TV, Ghirardelli
  Square and others with no page). Churches: 87 works in 46 churches → 71
  published on 34 pages, 6 already on the page, 10 unplaced or held.
  2026-11-30, batch `civic-art-guide-1989`: the Arts Commission's 1989
  *San Francisco Civic Art Collection: A Guided Tour* (SFPL copy,
  `sanfranciscocivi00arts`), which carries the collection on to the Art
  Enrichment works of 1975-88 and the parks' monuments. 183 entries in
  districts 1-6 (the airport district is outside the city) checked against
  each place's page; 31 entries on 22 pages for works not already there
  (related works at one place grouped). Parser and facts in
  `/mnt/project-files/south-end-1989/civic_*.py`.
- **Verified:** 2026-11-30, batch `park-monuments-1975`: the park
  monuments (entries 200-255) placed on place pages by hand. 24 published on
  13 pages (the Music Concourse, the de Young, the Academy of Sciences, the
  Temple of Music, the Tea Garden, the Shakespeare Garden, the Hall of
  Flowers, St. Mary's Square, Portsmouth Square, Lincoln Park, Embarcadero
  Plaza, Hamilton Rec Center and Pioneer Park); 16 declined, most already on
  the page from the Landmark 249 report or the 1989 civic art guide, and two
  (Beethoven, Grant) because the survey's gift dates conflict with the
  page's; 16 unplaced for want of a page (Main Drive statues, Redwood
  Memorial Grove, the Panhandle's McKinley, Lindley Meadow, the Ninth Avenue
  entrance, Candlestick Park). Private donors are not named. Script:
  `/mnt/project-files/sf-art-survey-1975/parks.py`. All four sections are
  now done.
- **Verified:** 2026-12-01, batch `art-survey-1953`: the survey's first
  edition (1953, `surveyofartworki1953sanf`, cited as `sf-art-survey-1953`),
  250 entries in the same five sections. Each checked against the 1975
  edition's placements and its page; almost everything still standing in
  1975 is already on its page. 11 published on 9 pages: the works the 1975
  edition never put on a page (Mothers House mosaics and Noah frescoes at
  the zoo, Zakheim's Alemany Health Center frescoes, the Washington High
  School reliefs) and private-building works gone by 1975 (Fairmont Circus
  Lounge, Clinton's Cafeteria, the Chamber of Commerce and Teachers
  Association murals, the Merchants Exchange ship paintings, the Haley Fiske
  bust). Works in buildings with no page (St. Francis and Drake hotels,
  Gump's, Eagleson's, the Santa Fe ticket office, Borden, Mt. Zion, the
  Marine Cooks hall, the Curb Exchange) left out. Script:
  `/mnt/project-files/sfpl-sweep/art_survey_1953.py`. The church section
  (400s) matches the 1975 church section and was not re-placed.
