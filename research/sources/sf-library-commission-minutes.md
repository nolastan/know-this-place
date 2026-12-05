# sf-library-commission-minutes — Minutes of the San Francisco Public Library Commission (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-library-commission-minutes-<meeting date>`, e.g. `sf-library-commission-minutes-2004-02-19`.
>
> - **Kind:** meeting minutes (scanned volumes, Internet Archive OCR) · **Tier:** primary · **Status:** done
> - **Search-invisibility:** high — scanned SFPL government documents, no index by branch.
> - **Coverage:** every volume on IA read for branch library buildings: 1919-45 (one volume, poor OCR, gaps), 1954-57, 1959-66 and 1973-2010. No volumes for 1946-53, 1958 or 1967-72 are on IA. Then 2011-2023 from sfpl.org (126 meetings, batch `library-commission-2011-2023`): 16 facts on 12 branch pages. 2012 and 2024-26 are not posted as year pages.
> - **Local corpus:** `research/corpora/sf-library-commission-minutes/` (IA `_djvu.txt`, one per volume)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** Minutes of the Library Commission's regular meetings, SFPL scans on
  the Internet Archive under the creator "San Francisco Public Library.
  Commission": `minutesofregular<year>sanf` (1974-2010) and, for 2000-08,
  further volumes `minutesofregula<year>sanf_<n>`. From 2002 the Branch Library
  Improvement Program (the 2000 Proposition A bond) brought every branch's
  design to the Commission: a design workshop, a peer review panel and, in
  2002-03, a vote on the design. The architects' presentations name the design
  firm, the project budget and what the renovation or new building would do.
- **Getting at it:** `https://archive.org/download/<id>/<id>_djvu.txt`.
  Items in the 2002-06 minutes open `AGENDA ITEM #N <BRANCH> … PEER REVIEW` or
  `DESIGN RECOMMENDATION`; the agenda printed ahead of each meeting repeats the
  heading with "Explanatory document", so skip those. Pages carry the footer
  `Library Commission M/D/YY`, which dates the item. From 2007 the minutes are
  printed web pages and items read `AGENDA ITEM NO. N. PEER REVIEW OF PROPOSED
  DESIGN FOR THE <BRANCH>`.
- **Earlier volumes:** IA items with odd numbers are older volumes:
  `minutesofregular1119sanf` (1919-45), `minutesofregular1619sanf` (Sept 1954-Jan 1957),
  `minutesofregular1219sanf` (1959-60), `minutesofregula1119sanf_0` (1961-62),
  `minutesofregula1119sanf_1` (1963-Jan 1965), `minutesofregular1196sanf` (1965-66),
  `minutesofregula1619sanf_0` (1973-74). From `minutesofregular1974sanf` each volume
  covers two years. 1954-66 meetings open "Proceedings of the … meeting … held <date>";
  1974-97 "The regular meeting … was held <weekday>, <date>". The OCR often breaks the
  heading's year (`195^`, `I960`), and some headings are missing, so check doubtful dates
  against the typed date at the top of the page. `/mnt/project-files/sf-library-commission/passages.py`
  pulls branch-library paragraphs with a date (`--lines` adds bare date lines for 1974-97).
- **Cautions:** a peer review panel's members are named with their firms in the
  same paragraph as the project's architect; take the architect only from the
  sentence that introduces the design team. The 2007-10-25 peer review names
  only panelists. Members of the public who speak are not page content.

## Passes

- 2026-11-25 — 1998-2010 (32 volumes): 14 findings (branch-libraries-2002-2010).
- 2026-11-25 — 1954-74 (7 volumes): 27 findings (branch-libraries-1954-1974), 23 on
  pages: the Appleton & Wolfard branches from commission to opening (Marina, Ortega,
  Merced, North Beach, Western Addition, Excelsior), builders (Leon Carlen, Wilner
  Construction), the Waden bequest naming for Bayview. 4 Eureka Valley findings held: no
  EAS address for 1 Jose Sarria Court.
- 2026-11-25 — 1974-97 (14 volumes): 22 findings (branch-libraries-1975-1997): community
  rooms, murals, Glen Park's move to 653 Chenery, the 1990-93 bond renovations, Chinatown's
  1996 reopening, the Portola branch fire of 1989, renamings.
- **Verified:** 2026-11-25 (1919-45 volume re-read: 12 findings on 4 pages, the Anza branch's architect John Reid Jr. and builder Frank J. Reilly (1931), the WPA branches at West Portal and Bernal Heights (H. A. Thomsen Jr. appointed, then Frederick H. Meyer, 1936) and the January 1945 report on how each branch was paid for. Learned: the volume's meetings are headed 'San Francisco, <date>', with OCR'd months and years ('Ley 12, 193^', 'I9I4.5'); early2.py dates by a fuzzy match, and years must be read by hand. 71 findings in all.) 2026-11-25 (1954-2010 read except the 1919-45 volume; 59 curated findings).

## 2011-2023 minutes on sfpl.org (2026-12-05)

- **Where:** year pages at `https://sfpl.org/about-us/library-commission/agendas-minutes/library-commission-meeting-minutes-<year>` (2011, 2013-19, 2022), `https://sfpl.org/library-commission-meeting-minutes-<year>` (2020, 2021, 2023), linked from `library-commission-agendas-minutes-resolutions`. PDFs (2020-21 partly HTML pages `/library-commission/minutes-<month>-<d>-<yyyy>`). Scripts `/mnt/project-files/sf-library-commission/2011/` (`minpdfs.txt`, `build.py` hand list, `publish.py`, env `LIB_PR`).
- **What is usable:** the City Librarian's and bond program reports on the last Branch Library Improvement Program openings (2011-14), renamings, awards; public comment on the Bernal Heights mural. Schedules are not facts: an opening is used only where a later meeting confirms it.
- **Yield:** 16 facts on 12 pages. The new North Beach branch (850 Columbus) sits on the old branch's parcel, so its groundbreaking goes on the 2000 Mason page.
