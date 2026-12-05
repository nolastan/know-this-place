# sf-hpc-minutes — Minutes of the San Francisco Historic Preservation Commission (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-hpc-minutes-<YYYY-MM-DD>` (the meeting date).
>
> - **Kind:** meeting minutes (HTML and PDF) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high: the minutes sit on two retired copies of SF Planning's old sites.
> - **Coverage:** February 2009 (the Commission's first meetings) – November 2026 (2019 on: 124 of the meetings found; 2023 thin).
> - **Local corpus:** `research/corpora/hpc-minutes/` (gitignored: `<YYYYMMDD>_cal_min.txt` per meeting)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the action minutes of the Historic Preservation Commission, which
  replaced the Landmarks Preservation Advisory Board in 2009. Each calendar
  item prints its case number (2009.0812A: A certificate of appropriateness,
  H permit to alter under Article 11, L landmark designation; from 2015 the
  long suffixes COA, PTA, DES, MLS, LBR), the property, the request, the
  speakers, and the action with the vote.
- **Where:** 2009 – 2014 on the old sf-planning.org site in SF Planning's
  meeting archive: `default.sfplanning.org/meetingarchive/planning_dept/sf-planning.org/index.aspx-page=1863.html`
  lists the years, each year page lists its meetings (one HTML page each).
  2015 – 2018 on SF Planning's archived sfgov.org site:
  `sfgov.org/sfplanningarchive/meetings/18?page=N`, each meeting at
  `/sfplanningarchive/meeting/historic-preservation-commission-<month>-<day>-<year>-minutes`
  (an HTML page or straight a PDF; a `-0` page for the same date is
  usually the Architectural Review Committee). 2019 on: the minutes PDFs
  ride in the next hearing's packet (`/mnt/project-files/hpc-packets/events.jsonl`
  lists them), and the rest are at
  `commissions.sfplanning.org/hpcpackets/<YYYYMMDD>_hpc_min.pdf`
  (`fetch19.py` tries every Wednesday).
- **How to get at it:** `/mnt/project-files/hpc-minutes/`: `crawl.py` and
  `html2txt.py` (2009-14), `fetch.py` then the Planning Commission's
  `norm.py` (2015-18), `extract.py`, `draft.py`, `build.py`.
- **What is usable:** final actions at a numbered address on certificates of
  appropriateness, major permits to alter, landmark designations (initiated
  or recommended to the Board) and Mills Act contracts. Legacy Business
  Registry items are their own source (`legacy-business-registry`) and are
  left out, as are surveys, code amendments, environmental review and
  review-and-comment items.
- **Cautions:** commissioners' names turn up in the recorded action ("as
  amended by Commissioner …"); they are cut. A street named for a person
  (Colin P. Kelly Jr. Street) breaks the sentence splitter.
- **Verified:** **2026-12-04** (February 2009 – December 2018: 150 meetings
  from the meeting archive and 85 from the sfgov.org archive, 980 calendar
  items). **266 findings, 261 resolved, 226 published on 177 pages (10 of
  them seeded where a held action met a second fact), 35 held for a page, 5
  unresolved.** A landmark's initiation and recommendation sit beside the
  Board's designation from `article-10-landmarks`; they are separate steps,
  not repeats. 55 Laguna (0857002) was not seeded: its other fact describes
  the Woods Hall Annex on a lot the 2016 building now covers.
- **Verified:** **2026-12-04** (2019 – November 2026: 124 meetings, 857
  calendar items; `fetch19.py`, then `norm.py`, `extract.py`, `draft.py`,
  `build19.py`, `publish19.py`). **129 findings, 127 resolved, 109
  published on 93 pages (7 seeded where an action met a second, older one),
  15 held, 3 declined (the landmark initiations and recommendations
  `article-10-landmarks` already gives for 2868 Mission, 2261 Fillmore and
  200 Rhode Island), 2 unresolved.** 3250 18th Street has no roll row and
  was not seeded. The PDF page header ("San Francisco Historic Preservation
  Commission Wednesday, …") falls mid-request and is cut before the
  purpose is read.
- **Verified:** **2026-12-05** (gaps pass: the 291 Wednesdays of 2019 –
  November 2026 with no minutes read were tried in the packets of the next
  five Wednesdays at
  `citypln-m-extnl.sfgov.org/Commissions/HPC/<M_D_YYYY>/Commission%20Packet/<YYYYMMDD>_hpc_min.pdf`;
  19 meetings found, 10 of them in 2023. `minutes-2019-2026-gaps.json`:
  **16 findings, all resolved, 13 published on 13 pages, 3 held; 67 Potomac
  seeded where its 2023 certificate met its 2026 Mills Act
  recommendation.** Scripts in `/mnt/project-files/hpc-minutes-gap/`.)
