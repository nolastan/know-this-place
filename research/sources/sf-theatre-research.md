# sf-theatre-research — WPA *San Francisco Theatre Research* monographs (1938-1942) (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-theatre-research-<volume>` (e.g. `sf-theatre-research-little-theatres`).
>
> - **Kind:** WPA history monographs, typescript (Internet Archive OCR, SFPL) · **Tier:** secondary · **Status:** done
> - **Search-invisibility:** high — 15 volumes of 300-850 pages, `sanfranciscothea<year><vol>sanf`.
> - **Coverage:** every volume with a scan read: vol. 12 *Little Theatres* (1940) whole; vol. 15 *Theatre buildings* Part I screened for sites; vols. 2-7, 9-11, 13, 14, 17 and 20 swept for street numbers and named halls (2026-12-25). Vol. 1 has no scan on the Internet Archive.
> - **Local corpus:** `research/corpora/sfpl-sweep/txt/` (vols. 12, 15) and `research/corpora/sf-theatre-research/` (the rest, with `_djvu.xml` for vols. 7, 9, 10) (gitignored)

- **What:** Lawrence Estavan's WPA project history of the San Francisco
  stage, 1849-1940, in 20 planned volumes: biographies of managers and
  actors (vols 1-6, 11, 20), foreign-language theatre (9-10), opera (7),
  minstrelsy (13), burlesque (14), little theatres (12), theatre buildings
  (15, Part I 1849-61) and famous playhouses (17).
- **How to get at it:** `https://archive.org/download/<id>/<id>_djvu.txt`;
  the OCR double-spaces words, so collapse whitespace before matching street
  addresses.
- **What is actually usable:** dated occupancies of surviving buildings by
  theatre groups, with the street number as printed. Most of the series is
  about theatres in the area burned in 1906, now on other buildings' lots.
- **Cautions:** the volumes quote newspapers at length; cite the newspaper
  date in the raw text. Residences used for amateur shows are private homes:
  not carried — unless the volume gives the house a chapter, as vol. 9 does
  André Ferrier's at 1470 Washington.
- **The OCR drops 3s into 5s.** Vol. 7's Leahy entry reads "1956" for 1936
  twice and 75 for 73; anything a fact hangs on (a year, a street number) is
  read on the page image, `https://archive.org/download/<id>/page/n<leaf>_w1000.jpg`,
  the leaf found by searching the `_djvu.xml` page by page.
- **The venue tables print their names in one run and their locations in
  another.** Vols. 9 and 10 end with "Theatres, halls, playhouses mentioned":
  the OCR gives all the names, then all the locations and years. Pair them in
  order and check the pairing on the halls you already know (the Cort on
  Ellis, Fugazi Hall at 678 Green, the Golden Bough at 1337 Sutter) before
  trusting a number from it; "II" is a ditto mark for the location above.
- **Vols. 9 and 10 are the ones that reach the 1930s.** The biography,
  minstrelsy and burlesque volumes (2-6, 11, 13, 14, 20) and vol. 17 *Famous
  playhouses* are about houses that burned in 1906: 297 number-and-street
  matches across them gave nothing placeable.
- **Verified:** 2026-12-01, vol. 12 *Little Theatres*
  (`sanfranciscothea194012sanf`): 20 street addresses, 2 published (Elks
  auditorium at 540 Powell, 1925; Kuster's Golden Bough at 1337 Sutter,
  1937); the Wayfarers', Theatre Union's and Players Club's playhouses have
  no page. Script: `/mnt/project-files/sfpl-sweep/little_theatres.py`.
- **Verified:** 2026-12-01, vol. 15 *Theatre buildings* Part I
  (`sanfranciscothea194015sanf`): about 45 location sentences screened
  against today's parcels. 1 published (Minerva Hall, 1856, on the corner lot
  at 380 Bush); Platt's Music Hall (Mills Building) and the 1882 Mechanics
  Pavilion (Civic Auditorium) already on their pages; the Melodeon's surviving
  building at 724 Montgomery has no page. Script:
  `/mnt/project-files/sfpl-sweep/theatre_buildings.py`.
- **Verified:** 2026-12-25, vols. 2-7, 9-11, 13, 14, 17 and 20
  (`findings/sf-theatre-research/vols-2-20-1938-1942.json`): 297 matches
  swept, 16 facts taken (11 new, 5 re-read from vol. 12), 9 published on 8 pages — the Teatro Italiano at the
  Community Playhouse (609 Sutter → `sutter-street/601`, 1934-35) and the
  Greenroom Playhouse (1725 Washington, 1936-37); Seragnoli's company at
  Fugazi Hall, the Scottish Rite Temple (1300 Van Ness) and the Verdi Club
  (2424 Mariposa); a 1938 benefit at the Casa degl'Italiani (678 Green); the
  German singing societies at California Hall (601 Polk, 1938); 'Doc' Leahy
  of the Tivoli, who died at 2111 Hyde in 1936 (a notable resident); André
  Ferrier's Théâtre d'Art Français in his house at 1470 Washington from 1921,
  now the Washington & Hyde Mini Park. 645 and 415 Broadway (the Liberty
  Theatre, the Unione Sportiva) have no EAS record. Vol. 17 now has OCR text
  and yielded nothing. Script: `research/tools/sf-theatre-research/sweep.py`;
  publishing: `publish_vols.py` beside it.
- **Left:** nothing that can be read. Vol. 1 has no scan. The little-theatres
  addresses written off on 2026-12-01 "for want of a page" were re-resolved
  as findings 0012-0016: 609 Sutter from that list had a page all along
  (`sutter-street/601`); 1749 Clay, 629 Green, 1566 California, 3029 Clay
  (Genthe's studio) and 74 Commercial have no EAS record today.
