# crocker-langley-directories — Crocker-Langley San Francisco city directories (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `crocker-langley-<year>`, e.g. `crocker-langley-1915`.
>
> - **Kind:** annual city directory (scanned, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — one 12 MB OCR file per year; nothing indexes it by address.
> - **Coverage:** 1915 (year ending June 1915) classified Apartment Houses and Hotels lists read: 189 names placed. 1926 and 1929 lists read against each other: 39 more; 1920 and 1922 the same way: 36 more; Polk's 1935 and 1937: 93 more; 1941 and 1943: 35 more; 1910 and 1912: 14 more; 1945-46 and 1948-49: 38 more.
> - **Local corpus:** `research/corpora/crocker-langley-directories/` (IA `_djvu.txt`, gitignored)

- **What:** the annual San Francisco directory (Crocker-Langley to 1929,
  then Polk's Crocker-Langley to the 1950s): an alphabetical list of
  residents and firms and a classified business section. Residents are
  people and barred. What a building page can use is the classified lists
  that name buildings: **Apartment Houses** and **Hotels** (name, number,
  street), and office buildings.
- **Items:** about 50 years on the Internet Archive, e.g.
  `crockerlangleysa0000unse_s4a3` (1915), `crockerlangleysa1910sanf`,
  `crockerlangleysa1926sanf`, `polkscrockerlang1935dire`. Search
  `title:(crocker-langley) AND title:(san francisco)`.
- **Method (1915):** `/mnt/project-files/crocker-langley/parse.py` cuts the
  two lists by line range (Apartment Houses from about line 708,221,
  Hotels from 750,895 in the 1915 OCR), parses `Name, number street`, maps
  the street to the repo's street directories and keeps exact number
  matches; `curate.py` keeps those whose roll year is 1914 or earlier and
  whose page does not already carry the name, as "In 1915 the building was
  an apartment house called the Aberdeen."
- **Cautions:** the directory for the year ending June 1915 was canvassed in
  1914, so a building the roll dates 1915 may postdate the listing; leave
  it. OCR garbles some names (Driscoil, Haleyon, Treylclay); fix only the
  obvious, drop the rest. Some addresses carry two names in one list (550
  Fell, 2044 Mission): drop both. Only the page's own number matches; an
  entry at another number on the same parcel is missed.
- **1926 and 1929:** `parse2.py` reads `crockerlangleysa1926sanf` and `crockerlangleysa1929dire` (no commas, much noisier OCR: Haleht for Haight, Byde for Hyde) and keeps only name, number and street that read identically in both; `curate2.py` publishes those on buildings the roll dates 1925 or earlier as "In 1926 the building was an apartment house called the Cornelius; it still carried the name in 1929." Of 904 and 1,683 parsed entries, 236 agree and 39 were new to their pages. Page images or a cleaner OCR would recover far more.
- **1920 and 1922:** `parse3.py` and `curate3.py` do the same for `crockerlangleysa0000hscr` (1920) and `crockerlangleysa0000vari_p8m6` (1922), on buildings dated 1919 or earlier. Here the OCR runs the Architects list into the apartments column, and architects are listed identically both years, so the 51 agreeing new names were read by hand and the architects and firms (Julia Morgan, John Reid Jr., Welsh & Carey ...) dropped. Several pages now show a name change (the Langham to the Dunloe at 141 Eddy, the Brunhilde to the Crocker at 857 Ellis).
- **1935 and 1937:** `parse4.py` and `curate4.py` (`polkscrockerlang1935dire`, `polkscrockerlang1937dire`; the list is headed Apartment Buildings), on buildings dated 1934 or earlier: 548 agree, 101 new, 93 kept after reading.
- **1941 and 1943:** `parse5.py` and `curate5.py` (`polkscrockerlang1941dire`, `polkscrockerlang1943dire`), on buildings dated 1940 or earlier: 386 agree, 47 new, 35 kept after reading. Names already on a page with "St." (from 1935) are now matched with or without the point.
- **1910 and 1912:** `parse6.py` and `curate6.py` (`crockerlangleysa1910sanf`, `crockerlangleysa1912sanfrich`; Apartment Houses from about line 514,590 and 511,075, Hotels 549,522 and 549,094), on buildings dated 1909 or earlier: 227 agree, but most were already on their pages from 1915; 14 new.
- **1945-46 and 1948-49:** `parse7.py` and `curate7.py` (`polkscrockerlang194546dire`, `polkscrockerlang194849dire`), on buildings dated 1944 or earlier: 518 agree, 50 new, 38 kept; spelling variants of a name already on the page (Penreth for Penreath, Lolo Bell) dropped.
- **Motion picture theatres:** `theatres.py` reads the classified Moving (Motion) Picture Theatres lists of 1915-1937 and keeps a theatre attested in two directories (or the clean 1915 list) at a page's exact address; `curate_theatres.py` holds the hand-read descriptions. 305 entries, 10 kept: most theatres are already on their pages or have none.
- **Next:** other years (1910, 1920, 1926, 1935) for the same two lists,
  which would date name changes; the office-building list.
- **Garages:** `garages.py` reads the classified Garages (1926 on, Automobile Garages) lists of 1915, 1922, 1926, 1929, 1935 and 1937; only names containing 'Garage' are kept (a garage listed under its proprietor's name is a person), attested in two directories or the clean 1915 list, at a page's exact address. `curate_garages.py` holds the hand-read list: 341 entries, 19 kept, five of them as site history where the roll dates the building after the listings. The 1926 and 1935 lists run long because their end heading was not found; only 'Garage' names parse, so the overrun adds nothing. The 1920 OCR has no Garages heading.
- **Buildings and halls:** `buildings.py` reads the classified Buildings, Halls and office-block lists of 1915, 1920 and 1922 (names with Building, Bldg, Hall, Temple, Block, Exchange, Arcade or Annex), attested in two of those directories or the 1915 list alone, at a page's exact address. `curate_buildings.py` holds the hand-read list: 28 kept, as the building's name in those years or as site history where the roll dates the present building later. Dropped: names the page already carries, owner-name buildings whose roll year is doubtful (101 Post), a page with no year built (621 Sansome), and Pile Drivers' Hall (457 Bryant), already told by the page.
- **Churches:** `churches.py` reads the classified Churches lists of 1915, 1929, 1935 and 1937 (414 entries at 263 addresses; 37 on a page and attested). `curate_churches.py` keeps 10 a page did not yet carry. The OCR's denomination headings drift (Catholic parishes fall under Presbyterian), so a denomination is named only where the church's own name carries it; pastors are cut from raw text.
- **Clubs, hospitals and other short lists:** `classified.py` reads the 1926-1937 Clubs, Hospitals and Dispensaries, Sanitariums, Baths, Bowling Alleys, Dance Halls and Billiard Rooms lists; only names carrying a non-person keyword, attested in two directories. 230 entries at 179 addresses, 16 on a page; `curate_classified.py` keeps 7 (Concordia and Francisca clubs, Morton/Sts. John, Park West Sanitarium, Sutter Hospital and others).
- **1941-49 theatres and churches:** `theatres2.py` and `churches2.py` read the 1941, 1943, 1945-46 and 1948-49 Motion Picture Theatres lists and the 1945-46 and 1948-49 Churches lists, paired with 1937's. Most theatres and churches were already on their pages or have none; `curate_theatres2.py` adds 3 theatres as site history (Midtown, Esquire, Uptown), `curate_churches2.py` 4 churches (Central Baptist, Catholic Apostolic, the Salvation Army's Corps No. 12 hall, and 439 Guerrero's Simpson Methodist and El Buen Pastor). The 1963 Polk directory (`polkssanfrancisc1963rlpo`) still has classified Theatres and Churches lists, paired with 1945-49 (`theatres3.py` found nothing new, `churches3.py` one); the 1953 and 1958 items have none in OCR and the 1968 one holds a street (criss-cross) directory of residents, which is not used. The 1941-49 texts are the IA djvu.txt files, copied into this corpus folder.
- **Verified:** 2026-11-29 (189 apartment-house and hotel names on 189 pages from 1915; 39 more from 1926-29 36 from 1920-22 93 from 1935-37 35 from 1941-43 14 from 1910-12 and 38 from 1945-49; and 10 motion picture theatres; 19 named public garages; 28 named buildings and halls 1915-22; 10 churches 1915-37; 7 clubs and hospitals 1929-37; 3 theatres and 4 churches 1941-63.)
