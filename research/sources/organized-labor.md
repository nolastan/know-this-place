# organized-labor — *Organized Labor*, San Francisco Building Trades Council weekly (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `organized-labor-<issue date>`, e.g. `organized-labor-1940-04-06`.
>
> - **Kind:** newspaper OCR · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high: page scans with machine OCR, no index.
> - **Coverage:** see the register row.
> - **Local corpus:** `research/corpora/organized-labor/` (gitignored: one `<date>.txt` per issue plus `issues.tsv`)
>
> Update this dossier at the end of every pass: the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** the weekly of the San Francisco Building and Construction Trades
  Council, 1900-1988. From about 1913 to the autumn of 1941 it printed a
  weekly list, "San Francisco County Building Contracts": each new building
  or alteration with its location, the work ("Two-story and basement frame
  flats"), owner, contractor and cost. The list is the same kind of record as
  `building-engineering-news` (1915-1932) and `pacific-constructor`
  (1932-1938), so its value is the years after those end: **January 1939 to
  September 1941**. It stops in late 1941. In 1947-48 it carried Bay Area
  project notes instead, too thin to mine.
- **Where:** Internet Archive, collection `sfstatelaborarchives` (Labor
  Archives and Research Center, SF State, via California Revealed), items
  `csfst_<n>`, one per issue (3,429 issues). Find them by
  `title:("organized labor") AND identifier:csfst_*`. The text is the
  `csfst_<n>_access_djvu.txt` file (not `csfst_<n>_djvu.txt`, which 404s).
  The items are `stream_only`, but the text file downloads plainly.
- **How to get at it:** scripts in `/mnt/project-files/organized-labor/`:
  `fetch.sh` (corpus), `extract.py` (splits each list on its "Cost $N"
  endings), `parse.py` (location: a house number; a side, street, offsets,
  direction and cross street; or a quadrant corner), `batch.py` (corner.py
  batch input), `nums.py` (EAS per street), `pub.py plan|publish` (env
  `OL_PR`). corner.py `--batch --json` places the offsets and corners; a
  placement needs exactly one passing lot.
- **What is actually usable:** alterations to downtown and Chinatown
  buildings with a firm as owner; 1939-41 flats and apartment buildings in
  the Marina, Richmond and Sunset; builders' house tracts (Henry Doelger,
  Stoneson Bros., Standard Building Co.), mostly on parcels with no page, so
  held. Holly Courts (the Housing Authority's 1940 "housing project") is on it.
- **Cautions:** the OCR interleaves columns, so a contract can pick up words
  from an advertisement or a speech beside it. Descriptions are generated only
  where every word of the work is common across the list, and raw.text keeps
  the entry only up to "Owner", then the owner clause rebuilt. Owners are
  mostly private people: never named; a firm is. An individual owner-builder
  is cut, and so is a contractor at the owner's address. The same contract is
  often reprinted in a later issue: it is one fact, dated by its first report,
  and a cost is given only where the reports agree. Alterations are placed
  only where the roll year is before the report; new buildings only where it
  is within two years.
- **Verified:** 2026-12-01 (1938-10 to 1941-12 fetched, 171 issues, 125 with
  a list; 4,237 entries extracted, 3,663 parsed; 604 numbered, 373 resolved;
  3,344 offset and 687 corner placements measured. Published 297 facts on 288
  pages, 72 of them seeded (flats, apartments, stores); 1,496 houses held.)
- **Verified:** 2026-12-01 (second pass, January 1932 to December 1938, the
  years of `pacific-constructor`, whose corner and offset entries were mostly
  left unplaced: 352 issues, 8,004 entries, 6,855 parsed. Published 413 facts
  on 395 pages, 45 seeded; 1,138 houses held. A contract already on the page
  from Pacific Constructor or B&EN, or held by them for the parcel, same kind
  within a year, is skipped (66). Files: `contracts-1932-1938.json`, run with
  `OL_YEARS=1932-1938`. parse.py's offset-list pattern is now atomic: a long
  run of offsets ending in "feet" hung the old one.)
- **Verified:** 2026-12-01 (third pass, the post-war lists. The contract
  list stops in autumn 1941; from May 1945 to September 1948 the paper runs
  "Building Permits" and "Contracts Awarded" lists for the whole Bay Area,
  in a new form: "Name, address, S. F. Builder for remodel of offices at
  270 5th St., S. F. Cost $12,000." 182 issues read with `pw.py` (split on
  "Cost", San Francisco numbered sites only): 310 entries, 178 on one
  parcel, 31 published on 29 pages (`permits-1945-1948.json`, `pubpw.py`).
  Daily Pacific Builder covers 23 May 1945 to 18 July 1947 from the city's
  own list, so a fact it already has on the page, or holds for the parcel,
  within a year, is skipped (45). Most new houses are printed at a corner
  with no quadrant ("at Ortega and 30th Ave.") and cannot be placed. A
  person named as owner and builder is never named; the builder at the head
  of a "Builder for" or "Contract for" entry is. 1942 to April 1945 has no
  list.)
