# sf-entertainment-commission-minutes — Minutes of the San Francisco Entertainment Commission (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-entertainment-commission-minutes-<YYYY-MM-DD>` (the meeting date).
>
> - **Kind:** meeting minutes (PDF) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high: the minutes are PDFs linked only from each meeting page on sf.gov.
> - **Coverage:** June 2022 – December 2025 (62 meetings).
> - **Local corpus:** `research/corpora/ent-minutes/` (gitignored: one `.txt` per minutes PDF)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the action minutes of the Entertainment Commission, which
  permits the city's nightlife venues. Each permit item prints its number
  (EC-####), the licensee, the d.b.a., the address and the permit type
  (place of entertainment, limited live performance, extended-hours
  premises), then the motion and the action.
- **Where:** `www.sf.gov/departments--city-administrator--entertainment-commission/events/past?page=N`
  (N from 1) lists the meetings; each meeting page links its draft and
  final minutes on `media.api.sf.gov`. sf.gov answers 429 when fetched
  quickly: wait 10 seconds between pages.
- **How to get at it:** `/mnt/project-files/ent-minutes/`: `crawl.sh`
  (run with `sh`; the mount is not executable), `extract.py`, `build.py`,
  `publish.py`, `seed.py`, `uptake.py`.
- **What is usable:** permits the Commission approved at a numbered
  address: a dated fact that a named business ran a venue there. One-time
  outdoor event permits are left out.
- **Cautions:** licensees are often people; they are never named. The
  business is named by its d.b.a. only, and a d.b.a. that names a person is
  left out ("the business here"). Commissioners' names in the motions are
  never carried over.
- **Verified:** **2026-12-05** (62 meetings, 176 permit items, 156
  findings: 113 published on 109 pages, 11 pages seeded where a held Legacy
  Business, Planning Commission, HPC, LPAB or Redevelopment Agency fact
  paired up, 35 held for a page). Minutes before June 2022 are not on
  sf.gov's meeting list.
