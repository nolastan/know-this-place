# sf-permit-architects — DBI new-building permits with their architects (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by source ids
> `sf-permit-architects-<permit number>`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** medium: the permit tracker shows one permit at a time, and nothing joins the architect to the building.
> - **Coverage:** new-construction permits (types 1 and 2) marked complete with an architect named (permits filed 2001 to 2026).
> - **Local corpus:** `/mnt/project-files/permit-architects/rows.json` (every type-1 row, 2,899 contacts on 972 permits).

- **What:** the Department of Building Inspection's Building Permits with
  Contractor, Subcontractor, Architect, Designer, or Engineer: one row per
  firm on a permit, with its role, the permit's description, proposed use and
  issue and completion dates.
- **Where:** DataSF `cw8k-gwb7`
  (`https://data.sf.gov/resource/cw8k-gwb7.json?$where=permit_type='1'`; use
  `curl -L`). Each permit links to its DBI tracker record.
- **How to get at it:** `/mnt/project-files/permit-architects/`: `build.py
  ROWS OUT` (firm names cleaned through its `CANON` table; general contractor
  is the first contractor that is not a subtrade or "Owner Builder"; stories
  and homes parsed from the description), `resolve_eas.py fetch` and `apply`,
  then `publish.py [--write]` (env `ARCH_PR`).
- **Cautions:**
  - Large projects file several new-building permits on one parcel (podium,
    towers, phases): one entry per page, the permit with the most stories.
  - Where the 2025 roll dates the building on the parcel before the permit
    was issued, the permit may be for a second structure, or the roll lags a
    replacement building: declined, not published.
  - Firm names are entered by hand and title-cased by DBI ("Hkit", "Som,
    Llp."); add new spellings to `CANON`. Rows whose "architect" is an
    engineer, consultant or developer map to `None` there and are dropped.
  - Contractors named as individuals are not used; firms only. Architects
    named only as a person with no practice (often an owner or drafter on a
    house) are dropped by `scrub.py`; a permit left with none is declined.
- **Coverage, 2026-12-05:** 278 completed permits with an architect; 135
  entries on 135 pages (40 seeded from cross-source held pairs: Planning
  Commission approvals, Board final maps and bond financing, OCII), 33
  declined, 76 held, 34 unresolved (new addresses EAS does not hold yet).
- **Wood-frame batch, 2026-12-05:** permit type 2 (new construction, wood
  frame: houses, two-family houses, small apartment buildings), `build.py
  rows2.json OUT new-wood-buildings-2001-2026 permit-architects-wood`:
  817 permits, 139 entries (71 pages seeded from held pairs), 451 held,
  most of them single houses whose parcel has no page.
- **Major alterations batch, 2026-12-05:** alteration permits (types 3
  and 8) complete, over $10 million, with an architect: 161 screened by
  hand, tenant improvements and maintenance set aside, 49 worded by hand
  (`alts_hand.py`, `build_alts.py`): 40 entries (2 pages seeded from held
  pairs), 6 held, 1 declined.
- **Verified:** 2026-12-05.
