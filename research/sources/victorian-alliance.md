# victorian-alliance — Victorian Alliance of San Francisco house-tour booklets, 1975-2018 (secondary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by one source id per
> booklet, `victorian-alliance-<year>-<area>`, e.g.
> `victorian-alliance-1994-cole-valley`.
>
> - **Kind:** house-tour programme booklets and a 1976 pocket landmarks guide (Internet Archive OCR, SFPL copies) · **Tier:** secondary (researched histories) · **Status:** done
> - **Search-invisibility:** high — the booklets are not indexed anywhere by address.
> - **Coverage:** the 23 items the Internet Archive holds (`victorianallianc00unse`, `_0` … `_13`, `1093unse`, `1595unse`, `1694unse`, `175unse`, `275unse`, `2475unse`, `2096unse`, `victorianalliancesanfrancisco_202207`, `_20220708`); `_3` (1978) has no text layer. All read. A second pass (batch `house-tours-more`) read the rest of the 44-item SFPL upload: tour booklets `northofpanhandle00unse` (1990), `alamosquarehouse2592unse` (1992), `pacificheightsso00unse` (1997), `buenavistaneighb00unse` and `aiatourmay15199800unse` (1998), `alamosquarehouse00unse` (1999), `libertyhillhisto00unse` (2001), `dubocetrianglehi00unse` (2002), `oakfellstreetare00unse` (2003), `annualhousetourp00unse` (2004), `treasuredhomesof00unse` (2005), `grandedamevictor00unse` (2006), `20220703_20220703_0248` (2016), plus two Mission guides in the same upload, `historicpreserva73unse` (Stanford Community Development Study, 1973) and `walkingtourthrou75unse` (1975). Passed over: `vaht-2012` (no text), `vasf-ht-2018` and the 1999 PDF (duplicates), `victorianwalkinn1975unse` (OCR unreadable), `victorianhouseto00unse` (undated, mostly repeats) and the garden tours.
> - **Local corpus:** `research/corpora/victorian-alliance/`

- **What:** each year's tour booklet gives a researched history of six to
  ten houses in one neighbourhood (Alamo Square, Mission, Noe Valley, Cole
  Valley, Panhandle, Presidio Heights, Eureka Valley, Duboce Triangle,
  Haight-Ashbury, Lower Haight): Water Department connection date, builder
  or architect, cost, first owners and later uses. The 1976 pocket guide
  adds an appendix of noteworthy unlandmarked houses.
- **How to get at it:** `/mnt/project-files/victorian-alliance/`: `skim.py`
  (paragraphs with years or build words), `cands.py` + `view.py` (the 1976
  guide's number-and-street mentions against pages), `facts.py` (the facts,
  hand-written per booklet), `draft.py`, `curate.py` (hand placements,
  rewordings, holds; PR number from `VA_PR`); `facts2.py`, `draft2.py`,
  `curate2.py` for the second pass (source id per booklet in
  `extra.source_page_id`). Run `curate.py` before `curate2.py`.
- **Cautions:** booklets disagree with each other and with pages; the later,
  better-researched booklets (1990s and 2007-2018) were preferred (e.g. 198
  Haight, 1550 Fell, 700 Hayes, 210 and 220 San Jose). The 1970s booklets
  repeat houses year to year (1045 Scott, 1198 Fulton, 824 Grove), so read
  them together. Every booklet names the current owners and their
  renovations: never carry those over. Raw text quoted in findings is cut to
  the historic part. OCR mangles some header addresses (left out).
- **Citation label:** "Victorian Alliance of San Francisco, Cole Valley house
  tour (1994)" with the item URL.

- **Verified:** 2026-11-30 (22 booklets with text: 188 facts, 112 published
  on 97 pages, 72 held on parcels without a page, 4 unplaced: 517 Baker,
  1623 Fulton, 212 Waller and 3998 23rd, whose lots are not certain).
  Second pass, same day: 15 more items, 101 facts, 49 published on 47
  pages, 48 held, 4 declined as repeating the page; batch 1's 1212 Fell
  date was declined as superseded by the 2003 guide.
