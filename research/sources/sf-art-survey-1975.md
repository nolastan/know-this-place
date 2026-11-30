# sf-art-survey-1975 — Art Commission, *A Survey of Art Work in the City and County of San Francisco* (1975) (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-art-survey-1975`.
>
> - **Kind:** catalogue of public and private art works (Internet Archive OCR, SFPL) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** high — 250 KB of OCR in one item, `surveyofartworki1975snip`.
> - **Coverage:** the works in or on buildings (sections 100-123, 301-403, 701-810) and the church section (501-550) placed; the park monuments (200-254) not done (most are in Golden Gate Park and the squares, which have place pages, not address pages).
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
