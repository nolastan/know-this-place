# snyder-index — J. W. Snyder, *Index of San Francisco Building, 1879-1900* (secondary index of a primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `snyder-index-cabn-<CABN issue date>`, e.g. `snyder-index-cabn-1889-06-15`.
>
> - **Kind:** typescript index (1973, 2 vols, Internet Archive OCR) of the *California Architect & Building News* contract lists · **Tier:** secondary (it transcribes the primary) · **Status:** open
> - **Search-invisibility:** high — the CABN itself is not online in full text; this index is the only searchable form of its "Building Intelligence".
> - **Coverage:** all 11,985 entries parsed; matched to pages only by owner name.
> - **Local corpus:** `research/corpora/snyder-index/` (IA `_djvu.txt`, two files)

- **What:** John William Snyder's 1973 paper (a master's thesis supervised by
  Joseph A. Baird Jr.) indexing the "Building Intelligence" contract lists of
  *The Quarterly Architectural Review* (1879), *The California Architect &
  Building Review* (1880-81) and *The California Architect & Building News*
  (1882-1900), by architect. Each entry gives the CABN volume, number, date
  and page, then the work (type of building or trade contract), location,
  owner and cost. Contractors are left out.
- **Where:** Internet Archive, SFPL collection: `indexofsanfranci01snyd`,
  `indexofsanfranci02snyd`. Download `https://archive.org/download/<id>/<id>_djvu.txt`.
- **How to get at it:** `/mnt/project-files/snyder-index/parse.py` turns
  the OCR into JSONL (architect heading, citation date, entry text).
  `match.py` finds pages on the entry's streets, with a roll year within
  three years, whose text names the entry's owner; read every hit by hand.
- **What is actually usable:** Contract facts and architect attributions for
  surviving 1879-1900 buildings, where the page already identifies the
  owner. Example: "Brick church, Fillmore near Fell, P.W. Riordan, $34,636"
  under Thomas J. Welsh, May 1897 (Sacred Heart Church).
- **Cautions:**
  - Locations are corners ("Pacific & Gough") or "near X" with no quadrant,
    number or lot size; only 39 entries give a number. The corner rule
    cannot place them, and the roll years of Victorian houses are too loose
    to decide among four corners.
  - The architect heading is the nearest all-capitals line above; OCR
    garbles it ("PISS IS & MOORE", "GSILFUSS") and a missed heading would
    misattribute a run of entries. Publish an attribution only when the page
    already agrees, or check the heading by hand.
  - Owners are named in the source. Name only owners who are the documented
    historic figure the page is about (Mary Ann Crocker, Archbishop Riordan).
  - Citation dates: the entry's date is the citation line above it; OCR
    sometimes runs two citations together.
- **Citation label:** "California Architect & Building News, May 20, 1897,
  as indexed in J. W. Snyder, Index of San Francisco Building, 1879-1900".

- **Verified:** 2026-11-29 (11,985 entries parsed, 146 owner-name hits, 4
  published: Sacred Heart Church's 1897 contracts, the Hibernia Bank's 1889
  foundation, the Crocker Old Ladies' Home contract of 1889, Martin
  Fragley's stable on Valencia. Hits whose architect disagrees with the page
  (Gaughran House: J. F. Dunn vs Pissis; Ohabai Shalome: John Lynott vs
  Meyer & Hyman) were left out and are worth a look against the CABN itself.)
