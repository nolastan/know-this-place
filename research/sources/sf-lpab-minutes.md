# sf-lpab-minutes — Minutes of the San Francisco Landmarks Preservation Advisory Board (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-lpab-minutes-<YYYY-MM-DD>` (the meeting date).
>
> - **Kind:** meeting minutes (HTML) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high: the minutes sit only on the retired copy of SF Planning's old sf-planning.org site.
> - **Coverage:** May 2001 – December 2008 (143 meetings); the 1998 – 2000 year pages list no minutes.
> - **Local corpus:** `research/corpora/lpab-minutes/` (gitignored: `<YYYYMMDD>_cal_min.txt` per meeting)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the action minutes of the Landmarks Preservation Advisory Board,
  the body the Historic Preservation Commission (`sf-hpc-minutes`) replaced
  in 2009. Each calendar item prints its case number (2004.0123A: A
  certificate of appropriateness, H permit to alter under Article 11, L
  landmark designation), the property with its block and lot, the request,
  the speakers, the board's comments, and the action with the vote. On
  certificates the board often only recommended approval to the Planning
  Commission; the drafts keep that distinction.
- **Where:** `default.sfplanning.org/meetingarchive/planning_dept/sf-planning.org/index.aspx-page=212.html`
  lists the years; the year pages are page ids 213 (1998) to 350 (2008),
  and each lists its meetings, one HTML page each.
- **How to get at it:** `/mnt/project-files/hpc-minutes/`: `crawl_lpab.py`
  (year pages, meetings, text), `lpab_extract.py` (items: request,
  action, ayes and noes, block and lot), `lpab_build.py` (findings).
- **What is usable:** board votes at a numbered address on certificates of
  appropriateness, permits to alter and landmark designations. Architectural
  Review Committee comments, continuances, environmental and Section 106
  reviews are left out, as are items whose action records no vote (149 of
  them, mostly comments).
- **Cautions:** board members' names turn up in the actions ("moved by …");
  they are never carried over. Ordinal streets are printed "16 th"; the
  build closes them up.
- **Verified:** **2026-12-04** (143 meetings, 479 calendar items). **207
  findings, 198 resolved, 169 published on 143 pages (7 of them seeded where
  a held vote met a second fact: 1405 McAllister, 451 Pacific, 962 Battery,
  1050 Sansome, 845-851 Beach, 406-408 Jackson, 988 Guerrero), 28 held for
  a page, 1 declined, 9 unresolved.** Read every action for a second motion:
  a failed motion's tally can come first (918 Minnesota failed 3-4, then
  passed 5-2 with a condition; 704 Tennessee failed 3-2 and was continued,
  so only its later 4-3 vote is published). Audit, 2026-12-05: a motion to "accept staff's recommendation and approve" is an approval, not a recommendation; 27 drafts had read it as one and were corrected. 750 2nd Street was not seeded:
  its other fact concerns the building the 2013 one replaced. 461 2nd Street
  (the Clock Tower lofts) is a condominium unit lot and was left held.
