# legacy-business-registry — San Francisco Legacy Business Registry applications (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `legacy-business-registry-<nomination number>`, e.g.
> `legacy-business-registry-lbr-2026-27-003`.
>
> - **Kind:** PDF application packets with a text layer · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high: the registry's public face is a map and a list of names; the dated address history sits in each business's PDF packet.
> - **Coverage:** every application linked from the registry's map layer, 2015-2026 (498 packets, 496 read).
> - **Local corpus:** `research/corpora/legacy-business/` (gitignored: `lb.json` the layer, `txt/<md5[:12]>.txt` one `pdftotext -layout` file per packet, `urlmap.json`)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** Since 2015 the Office of Small Business has kept a registry of
  businesses and nonprofits that have operated in San Francisco for 30 years
  or more (20 if at risk of displacement). Each listing went through a packet:
  the applicant's form, the Office's staff report, the Historic Preservation
  Commission's resolution and the Small Business Commission's. Criterion 1 of
  the staff report and of the form lists **every San Francisco address the
  business has occupied, with years**: "2138 Chestnut Street (1967 –
  Present)", "348 Precita Avenue from 1980-Present". That list is the fact
  this source gives a page: a dated occupancy of a building by a named
  business.
- **Where:** the registry map's ArcGIS layer,
  `https://services.arcgis.com/Zs2aNLFN00jrS4gG/arcgis/rest/services/legacy_biz/FeatureServer/0/query?where=1%3D1&outFields=*&f=json&resultRecordCount=2000`
  (559 rows, one per location; 498 distinct `LBR_Application` URLs on
  `api.sf.gov/documents/...` or `sfosb.org`). Fields used: `Business_Name`,
  `Business_Type`, `Nomination_Number`, `LBR_Application`.
- **How to get at it:** fetch the layer, download each distinct
  `LBR_Application`, `pdftotext -layout`. Scripts:
  `/mnt/project-files/legacy-business/` (`fetch.py`, `parse.py`, `draft.py`,
  `curate.py`). The location lines come in two shapes, bullets with a
  parenthesised span and "<address> from <year> to <year>"; `parse.py` reads
  both across the whole packet, and `draft.py` merges repeats of the same
  address.
- **What is actually usable:** the business name, each address and its years.
  Written as "X was here from 1982 to 1984." or "X has been here since 1980;
  it had opened in San Francisco in 1943." A business still trading is the
  current occupant, which rule 3 allows; nothing about its owners or staff.
- **Cautions:**
  - **People.** Packets name founders, owners, family members and staff on
    every page. None of that is used: the business's own name only.
    Medical, dental, optometry and legal practices are skipped, because their
    names are usually a person's.
  - **Reused staff reports.** Some staff reports were written from another
    business's report and keep its location lines: the Pacitas Salvadorean
    Bakery packet lists Precita Eyes' two addresses, and the Fugazi Travel
    packet lists Comix Experience's 305 Divisadero. `draft.py` drops those
    three by hand. Look for an address claimed by two businesses with the same
    start year, or a location line found only in one packet.
  - **The building may be gone.** A business that left in 1960 occupied the
    building then standing. `curate.py` declines where the roll's year built
    is after the business left (18 in the first pass).
  - **Addresses outside the city** (Mill Valley, Berkeley, South San
    Francisco branches) fail EAS and stay unresolved. Locations that ended in
    1909 or earlier are skipped under the renumbering rule.
  - **Single facts.** A parcel with no page is held, not seeded
    (`check.py --held`): 244 in the first pass.
- **Citation label:** name `San Francisco Office of Small Business, Legacy
  Business Registry application and staff report, <business> (<nomination>)`;
  label `Legacy Business Registry application, San Francisco Office of Small
  Business`; query the packet URL.
- **Coverage:** `registry-2015-2026`: 498 packets; 2 failed to download
  (Globus Books among them), 18 have no location list the parser reads, 16
  skipped by type. Reopens as the registry adds businesses: rerun the layer
  query and read the packets whose nomination number is new.
- **Verified:** 2026-11-30 (1,052 findings for 461 businesses, 932 resolved,
  576 published on 514 pages, 94 declined because the page already names the
  business, 18 declined because the building was replaced, 244 held, 120
  unresolved. Learned: a staff report can carry another business's location
  lines.)
