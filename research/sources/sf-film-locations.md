# sf-film-locations — Film Locations in San Francisco (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-film-locations`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** low: the rows are indexed, but no page joins them to a building.
> - **Coverage:** every row naming a street number (as loaded 20 February 2026).
> - **Local corpus:** none; the export is re-fetched from the API.
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the San Francisco Film Commission's list of filming locations
  for features and television shot in the city since the 1910s: title,
  release year, location text, production company, director, writer, actors
  and an occasional "fun fact".
- **Where:** DataSF `yitu-d5am`
  (`https://data.sf.gov/resource/yitu-d5am.json?$limit=5000`; the old
  `data.sfgov.org` host now answers with a redirect, so use `curl -L`).
- **How to get at it:** `/mnt/project-files/film-locations/`: `build.py`
  (rows with a street number, or naming a landmark in its `LM` table, to findings), then `resolve_eas.py fetch` and
  `apply`, `landmarks.py`, then `publish.py [--write]` (env `FILM_PR`).
- **What is usable:** a location text with a street number ("Fairmont Hotel
  (950 Mason Street)", "2104 Broadway"). About 1,400 rows name only a
  landmark, street, park or intersection and are not read.
- **Cautions:**
  - The year is the release year, not the shooting date.
  - The dataset's own geocoded point is often off; the address text is
    what is resolved (only 3 of 550 placements sat more than 300 m from the
    dataset's point, all dataset geocoding slips).
  - The assessor's year built on large parcels (the Fairmont, Grace
    Cathedral) is the newest wing, so older films there are declined as
    predating the building; that is conservative, not wrong.
  - The title column mixes films and series seasons ("Looking Season 2 ep
    205"); the season text is cut and the year kept.
  - Actors are never named; directors only when one is credited.
- **Coverage, 2026-12-05:** 858 film-and-address findings (106 placed
  by landmark name with `landmarks.py`: City Hall, Coit Tower, the Ferry
  Building and nine more); 415 entries on 361 pages (pages with more than
  four films get one grouped entry), 203 declined or grouped, 154 held for
  a page, 86 unresolved. Batch `film-places-2026` (`build_places.py`, then
  `publish.py <file> --write`): rows naming a park, square, plaza or park
  building with a place page, 107 findings, 52 entries on 33 place pages.
  Golden Gate Park's own places carry no parcel in `place.json`: use the
  park's parcel 1700001. Batch `film-landmarks-2026` (`build_lm2.py` with
  the hand list `lm2.txt`, 140 named hotels, churches, bars, restaurants
  and theatres mapped to their street address, then `resolve_eas.py` and
  `publish.py <file> --write`): rows naming such a building with no street
  number and not already taken by `build.py`, 60 findings, 39 published on
  32 pages, 5 held, 10 declined. Streets, intersections, bridges, piers and
  neighborhoods stay unread.
- **Verified:** 2026-12-05 (address resolution compared with the dataset's
  own points: 547 of 550 within 300 m).
