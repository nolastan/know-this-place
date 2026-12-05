# sf-municipal-green-buildings — Municipal Green Building Inventory (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-municipal-green-buildings`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** low: the rows are public, but no page joins them to a building.
> - **Coverage:** all 92 rows (LEED-certified city-owned projects, 2007 to 2024).
> - **Local corpus:** `/mnt/project-files/green-buildings/rows.json`.

- **What:** the Department of the Environment's list of LEED-certified
  projects the city owns or operates (municipal projects of 10,000 square
  feet and up must certify): project name, gross area, rating system and
  version, level, certification date, address.
- **Where:** DataSF `yuvm-3ujh`
  (`https://data.sf.gov/resource/yuvm-3ujh.json?$limit=5000`; use `curl -L`).
- **How to get at it:** `/mnt/project-files/green-buildings/`: `build.py ROWS
  OUT` (wording by rating system: new construction, interiors, operations
  and maintenance, core and shell; a hand table names the department an
  interiors project was fitted out for, and four large projects are worded
  by hand), `resolve_eas.py fetch` and `apply`, then `publish.py OUT
  [--write]` (env `GREEN_PR`).
- **Cautions:**
  - SFO, Hetch Hetchy and watershed projects (outside the city) and pier
    addresses with no street number are skipped.
  - "Renovation" in the project name means an existing building: worded as
    a renovation, not as design and construction.
  - Interiors certifications name the city department, never staff.
  - Re-run when the department adds rows (the list grows by a few a year).
- **Coverage, 2026-12-05:** 92 rows; 30 outside the city, on piers or for a
  private tenant skipped; 57 findings; 51 entries on 45 pages (5 seeded from
  held pairs with DBI permits and a Civic Art work: the Islais Creek Muni
  yard, the Selby fleet shop, the Burke warehouse, the Galvez Avenue community facilities, the Mission Bay Public Safety
  Building), 5 held for a page (fire stations, recreation centers), 1
  unresolved (1445 Market).
- **Verified:** 2026-12-05.
