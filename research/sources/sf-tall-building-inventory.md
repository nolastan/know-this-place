# sf-tall-building-inventory — Tall Building Inventory (secondary, city dataset)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-tall-building-inventory`.
>
> - **Kind:** city dataset (Socrata) · **Tier:** secondary · **Status:** done
> - **Search-invisibility:** medium: the structural attributes were read from
>   permit plans at DBI and are not published per building anywhere else.
> - **Coverage:** all 180 rows (inventory as of October 1, 2018).
> - **Local corpus:** `/mnt/project-files/tall-buildings/rows.json`.

- **What:** the city's inventory of tall buildings (about 240 feet and up,
  plus some shorter towers), compiled for earthquake-resilience planning:
  height, stories above and below grade, structural material and system,
  foundation, facade material, completion and retrofit dates, and the
  document each was read from (plans at DBI, BORP reports, peer reviewers,
  Emporis).
- **Where:** DataSF `5kya-mfst`
  (`https://data.sf.gov/resource/5kya-mfst.json?$limit=5000`; use `curl -L`).
- **How to get at it:** `/mnt/project-files/tall-buildings/`: `build.py ROWS
  OUT` (one structure finding per row, plus a retrofit finding where the
  retrofit date is after completion), `resolve_eas.py fetch` and `apply`,
  then `publish.py OUT [--write]` (env `TALL_PR`).
- **Cautions:**
  - Rows read from Emporis are skipped (not a primary record).
  - The row's `mapblocklot` is the parcel: an EAS match on another block
    is dropped, and an unresolved row is placed on the page whose `apn` is
    the inventory's block/lot.
  - Several towers can share one parcel (Embarcadero Center, Golden
    Gateway, One Market's Spear and Steuart towers): one entry per page,
    the tallest.
  - Where the assessor's roll dates the building on the parcel more than
    three years from the inventory's completion year, the row is declined:
    the page is usually an older building on the same lot (One Market,
    Bank of California, the St. Francis), or the tower was not built
    (Oceanwide Center).
  - Many towers without pages are condominiums or Golden Gateway and
    Embarcadero Center parcels: held for a page.
- **Coverage, 2026-12-05:** 180 rows, 9 from Emporis skipped, 2 too thin;
  174 findings (5 retrofits); 127 entries on as many pages (3 seeded from
  held cross-source pairs: Golden Gateway's Buckelew House, One Embarcadero
  Center, the Van Ness Holiday Inn), 23 declined, 24 held.
- **Follow-up, 2026-12-05:** the Infinity's taller tower placed on the
  condominium's building page (300 Spear); 706 Mission declined (the
  inventory's 2010 completion is the planned date; built 2020).
- **Verified:** 2026-12-05.
