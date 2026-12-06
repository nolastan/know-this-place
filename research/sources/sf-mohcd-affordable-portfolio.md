# sf-mohcd-affordable-portfolio — MOHCD Affordable Housing Portfolio (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-mohcd-affordable-portfolio`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** open
> - **Search-invisibility:** low: the rows are public, but no page joins them to a building.
> - **Coverage:** the 441 100%-affordable developments (new and preservation), complete.
> - **Local corpus:** `/mnt/project-files/affordable-portfolio/rows.json` (850 rows).

- **What:** the Mayor's Office of Housing and Community Development's
  portfolio of affordable housing financed by MOHCD, the Redevelopment
  Agency or OCII, or required by the Planning Code: development name and
  address, new construction, rehabilitation or adaptive reuse, program
  (Multifamily Rental, Small Sites, RAD, HOPE SF, Homekey), lead agency,
  completion date, units, and units set aside for seniors, formerly
  homeless people and transition-age youth.
- **Where:** DataSF `pyxv-n29e`
  (`https://data.sf.gov/resource/pyxv-n29e.json?$limit=5000`; use `curl -L`).
- **How to get at it:** `/mnt/project-files/affordable-portfolio/`: `build.py
  ROWS OUT`, `resolve_eas.py fetch` and `apply`, then `publish.py OUT
  [--write]` (env `MOHCD_PR`).
- **Cautions:**
  - Inclusionary rows are a few below-market units in a market-rate
    building, and ownership-program rows (condo conversion, limited equity,
    second loans) are units, not buildings: skipped.
  - Transitional housing is skipped: shelter addresses are not published.
  - The completion date of a rehabilitation can be a later refinancing
    rehab; it is worded as "rehabilitation ... completed".
  - The Small Sites Program began in 2014: older rows carrying that label
    are worded without it.
  - Several developments share one parcel (Alice Griffith, Hunters View):
    worded "a building on the site".
  - New construction is declined where the roll dates the building more
    than three years from the completion; rehabilitation where the roll
    dates the building after it.
  - Seeding pairs with permit-architects facts: copy only the paired ids'
    records from a scratch run of that source's `publish.py`, never commit
    its whole re-run (it undoes `scrub.py`).
- **Coverage, 2026-12-05:** 850 rows; 392 findings; 291 entries on 289
  pages (33 seeded from held cross-source pairs), 17 declined, 72 held for
  a page, 12 unresolved (multi-address rows such as "1441 & 1443 Chinook").
- **Bond issuances, 2026-12-05:** MOHCD Bond Issuances (DataSF `2sdw-jdpk`,
  68 multifamily revenue bond issues, no addresses) joined to the portfolio
  by development name (`build_bonds.py`, `publish_bonds.py`; page source id
  `sf-mohcd-affordable-portfolio-bonds`): 41 published, 3 declined where the
  page already has the Supervisors' authorization, 5 held with their
  development. 15 market-rate issues (Fillmore Center, Rincon Center) left.
- **Verified:** 2026-12-05.
