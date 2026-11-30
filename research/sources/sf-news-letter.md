# sf-news-letter — *San Francisco News Letter and California Advertiser*, weekly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `sf-news-letter-<issue date>`, e.g. `sf-news-letter-1912-07-27`.
>
> - **Kind:** society and business weekly (scanned half-year volumes, Internet Archive OCR) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — 45 volumes of OCR, reachable item by item; not in CDNC's searchable run for these years.
> - **Coverage:** July 1906 to 1928 swept once for building sentences (45 volumes); corner-only mentions unplaced.
> - **Local corpus:** `research/corpora/sf-news-letter/` (IA `_djvu.txt`, one file per volume; `all_ids.txt` lists the items)
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the *San Francisco News Letter and California Advertiser*, a
  Saturday weekly (founded 1856) of society, finance, insurance, theatre and
  motoring columns. After the 1906 fire its automobile pages ("Auto Row" on
  Van Ness), insurance column and business notes report new showrooms, office
  buildings, bank and insurance headquarters, hotel openings and remodels,
  often with the address and architect.
- **Where:** Internet Archive, SFPL scans, items `sfnewsletter…unse` (and a
  few irregular identifiers; `all_ids.txt` holds the list used).
- **How to get at it:** `/mnt/project-files/sf-news-letter/`: `sweep.py`
  takes every sentence with an SF street number or corner and building
  language and dates it by the nearest issue line (254 sentences, `sweep.txt`);
  `draft.py` writes the findings file with street fields for `resolve_eas.py`;
  `curate.py` rewords, places by hand, holds or rejects, and publishes.
- **What is actually usable:** a firm opening, moving into, building or
  remodelling at an address, with the date, sometimes the architect and cost.
- **Cautions:**
  - Society notes name private people and their homes: never used.
  - Addresses before the 1909 renumbering are checked by hand; most of lower
    Van Ness's 1906-1915 auto-row numbers no longer exist (22 of 33 numbered
    findings unresolved for this reason).
  - Many showrooms and bank buildings were later replaced: check `--overlap`
    and frame the fact as site history ("the building then here").
  - Puff pieces and advertisements run together; a claim that conflicts with
    the page's documented building (222 Sansome) is rejected, not reconciled.
- **People:** firms, architects and builders are named; owners, managers and
  society figures are left out.
- **Citation label:** "San Francisco News Letter, July 27, 1912" with the item URL.

- **Verified:** 2026-11-30 (45 volumes, 1906-1928: 254 building sentences,
  33 numbered findings and 2 corners placed by name (Royal Insurance at 201 Sansome, the Chronicle at 901 Mission): 12 published on 12 pages, 1 held (644 Geary),
  1 rejected, 22 unresolved). Open: the other corner-only items (Van Ness auto
  showrooms at Sutter, Geary, Post, California, Turk; the Fireman's Fund at
  Sansome and California, 1915; the Clift at Geary and Taylor, 1913; the
  Chronicle at Fifth and Mission, 1924) could be placed with corner lookups.
