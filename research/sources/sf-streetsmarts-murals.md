# sf-streetsmarts-murals — StreetSmARTS Murals (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-streetsmarts-murals`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** done
> - **Search-invisibility:** low: the rows are public, but no page joins them to a building.
> - **Coverage:** all 67 rows.
> - **Local corpus:** none; the export is re-fetched from the API.

- **What:** murals painted on private buildings through StreetSmARTS, the
  San Francisco Arts Commission and Public Works program that pairs artists
  with property owners to deter graffiti: address, artist, fiscal year or
  year.
- **Where:** DataSF `wg8w-68vc`
  (`https://data.sf.gov/resource/wg8w-68vc.json`; use `curl -L`, the old
  `data.sfgov.org` host redirects).
- **How to get at it:** `/mnt/project-files/streetsmarts/`: `build.py`, then
  `resolve_eas.py fetch` and `apply`, then `publish.py [--write]` (env
  `MURAL_PR`).
- **Cautions:** artists are named (public artwork credit); property owners
  are never named. The dataset is small and no longer updated.
- **Coverage, 2026-12-05:** 67 findings; 37 published (4 on pages seeded
  because a mural paired with a held fact from another source: 1233
  Divisadero, 1496 Oakdale, 504 Clement, 1548 Ocean), 18 held for a page,
  1 declined, 11 unresolved.
- **Verified:** 2026-12-05.
