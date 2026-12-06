# sf-civic-art-collection — Civic Art Collection (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-civic-art-collection`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** low: the rows are public, but no page joins them to a building.
> - **Coverage:** rows with a street number and a year, outside SFO (as loaded April 2024).
> - **Local corpus:** `/mnt/project-files/civic-art/rows.json` (the 1,038-row export).

- **What:** the San Francisco Arts Commission's Civic Art Collection:
  sculpture, murals, mosaics, tapestries and other works the city owns,
  with title, artist, creation date, medium, facility, street address and
  where in the facility the work sits.
- **Where:** DataSF `r7bn-7v9c`
  (`https://data.sf.gov/resource/r7bn-7v9c.json?$limit=5000`; use `curl -L`).
- **How to get at it:** `/mnt/project-files/civic-art/`: `build.py ROWS OUT`
  (one finding per distinct work and address; "Last, First" artists
  reordered; bracketed and "(panel n of n)" title parts cut), then
  `resolve_eas.py fetch` and `apply`, then map park parcels to place pages
  (a parcel listed in a `place.json` gets the place page's path), then
  `publish.py [--write]` (env `CIVIC_PR`).
- **Cautions:**
  - The year is the creation date, not the installation date: works older
    than the building on the parcel today are declined, which drops moved
    and early pieces (an 1814 Shakespeare bust).
  - Whole commissions are catalogued piece by piece (21 at Laguna Honda, 21
    at the General Hospital, six lamps at the Chinatown library): pages with
    more than three new works get one grouped entry.
  - Works already on a page from the 1975 Art Survey or Art Commission
    minutes are declined by title or by the artist's surname.
  - "City Agency" rows are works inside city buildings; SFO rows are out of
    the city and skipped.
  - After seeding pages from held pairs, re-run `publish.py`, not
    `ocii/uptake.py`, for this source's own held works: uptake does not know
    the grouped entries and would publish them one by one.
- **Coverage, 2026-12-05:** 349 works with a street number; 111 entries on
  84 pages (13 on park place pages, 6 pages seeded from cross-source held
  pairs), 187 declined, 11 held, 40 unresolved. About 270 rows name only a
  facility, park or intersection (the 3rd Street light-rail stations,
  Golden Gate Park): unread.
- **Place pages, 2026-12-05:** `build_places.py` maps facility names (and,
  in Golden Gate Park, the location text) to place pages, then `publish.py
  <file> --write`: 105 works, 33 entries on 27 place pages (batch `civic-art-places-2024`).
  Facilities with no place page (the 3rd Street light-rail stations,
  Octavia Boulevard, sidewalks) are left.
- **Verified:** 2026-12-05.
