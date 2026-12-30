# underwriters-fire-patrol — Underwriters' Fire Patrol annual reports (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `underwriters-fire-patrol-<report year>`, e.g. `underwriters-fire-patrol-1910`.
>
> - **Kind:** insurers' fire-patrol annual reports (scanned, Internet Archive) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — the fire tables are printed sideways and the OCR of them is noise; only the street index at the back is legible.
> - **Coverage:** the 1907-1910 volume's fire tables (162 page images) and the 1900-1906 volume's (261) swept for large building losses at addresses with a page; 1879-1899 unread, and 1900-1910 rows outside the Mission and Eureka Valley held back for the 1909 renumbering.
> - **Local corpus:** none committed; page images fetched on demand.
>
> Update this dossier at the end of every pass — the `Verified:` line, the
> coverage note, and anything the pass learned about getting at the source.

- **What:** The annual report of the Underwriters' Fire Patrol of San
  Francisco, the insurance companies' salvage corps, 1879-1933. Each year to
  1910 prints "Fires and Alarms": every alarm the Patrol answered, with date,
  time, box, construction (frame, brick, iron), location, how occupied, cause,
  and insurance and loss on the building and on the contents. An "Index to
  Fires and Alarms" by street closes each year. The 1913 and 1933 reports hold
  only the directors' report and totals.
- **Where:** Internet Archive, SFPL collection: `annualreportofun1879unde` to
  `annualreportofun1891unde` (one a year), `annualreportofun18931899`,
  `annualreportofun19001906u`, `annualreportofun19071910u`,
  `annualreportofun1913unde`, `annualreportofun1933unde`. Page images:
  `https://archive.org/download/<id>/page/n<leaf>.jpg`; the hOCR page index
  (`<id>_hocr_pageindex.json.gz`) finds the table leaves (long, letter-poor
  pages). In 1907-1910 they are n34-63 (1907), n108-148 (1908), n191-234
  (1909), n277-323 (1910). In 1900-1906 they are n31-65 (1900), n103-141
  (1901), n181-223 (1902), n267-310 (1903), n358-403 (1904), n447-491
  (1905), n535-561 (1906, the whole year, the quake months included); each
  year's street index follows its tables (n66, n142, n224, n311, n404, n492,
  n562). Leaf = printed page + 5 in 1900.
- **How to get at it (2026-12-30, simpler):** `apt-get update && apt-get
  install tesseract-ocr`, then per leaf: fetch, rotate −90°, and run
  `tesseract --psm 6` on the whole leaf at the scan's own resolution with
  `OMP_THREAD_LIMIT=1`. It takes about 2.5 s a leaf and reads location,
  occupancy and the money columns well enough to match a street and number
  (261 leaves in 6.5 minutes, four at a time). Match the pairs against
  `corpus.jsonl` (spelled-out ordinals, "Twenty-second", and from 1906
  numeric ones, "16th St"), keep pages whose roll year is at or before the
  fire, then read each survivor on the page image; at 55% scale a whole leaf
  is legible. Cropping a row by the OCR's line index or word box is
  unreliable — view the whole leaf. **Earlier pass (2026-11-29):** `/mnt/project-files/fire-patrol/` (gone from later containers): `prep.py` fetches
  and rotates the leaves (−90°, 2× scale); `cand.py` finds the table's
  vertical rules, OCRs the building-loss column alone (it reads cleanly once
  isolated) and keeps rows of $450 or more; `month.py` OCRs the centred month
  headings; `rowocr.py` OCRs the location span of each candidate row; a
  street-and-number match against `corpus.jsonl` then picks rows worth reading
  by eye. Run tesseract with `OMP_THREAD_LIMIT=1` and at most four at a time:
  full-page OCR of a 6866-pixel rotated leaf takes minutes and is not needed.
- **What is actually usable:** a fire with its date, occupancy, cause and the
  dollar loss to building and contents: "On March 29, 1910 a fire in the
  clothing store here, caused by electric wires, did $1,965 damage to the
  frame building and $9,835.20 to the stock." Small chimney fires (most rows)
  are left out.
- **Cautions:**
  - A ditto mark in the date column means the day above; the month heading
    may sit on an earlier leaf. Without a legible day the fact is dated to the
    month.
  - **February and March share weekdays in a non-leap year** (1902 among
    them), so the weekday check cannot tell them apart; use the line order
    against the month heading in the OCR. In the other years the printed
    weekday confirms the month, and caught 708 Castro on August 2, not July.
  - **Before 1909 the number is trusted only in the Mission and Eureka
    Valley** (RUNBOOK's renumbering traps), as in `sffd-reports`. 37 matched
    rows elsewhere, Pacific Heights and the Western Addition mostly, wait for a
    cross-street check; the box number is a fire-alarm box at a corner, and a
    box key from the Fire Alarm Telegraph reports would give one.
  - A spelled-out ordinal matches a street and an avenue alike: "526 Seventh"
    (a hay barn, box 152) is Seventh Street, not Seventh Avenue.
  - A range ("1763-65 Mission") must match a page on the same side of the
    street; check parity.
  - Most large 1907-10 fires were downtown or in South of Market, where the
    building that burned has usually been replaced: the roll year must be at
    or before the fire, and the use and size must fit (an iron hay barn is not
    today's one-storey house).
- **People:** the tables name no owners or occupants.
- **Citation label:** "Thirty-Sixth Annual Report of the Underwriters' Fire
  Patrol of San Francisco, for the year ending December 31, 1910" with the
  leaf URL.

- **Verified:** 2026-12-30 (1900-1906 volume: 261 table leaves, about 8,000
  rows; 347 rows matched a page's street and number, 68 on a page whose roll
  year is at or before the fire, 31 of them in the Mission and Eureka Valley,
  6 published: 55 Brosnan (1900), 708 Castro (1900, the patrol's figures added
  to the Call's account of the same fire), 3175 17th (a broom factory, 1902),
  4522 20th (1902), 1253 Guerrero (April 3, 1906) and 2700 Mission (December
  1906). Learned: whole-leaf OCR is fast enough that the column trick isn't
  needed; the renumbering, not OCR, is what limits this volume.)
- **Verified:** 2026-11-29 (1907-1910 volume: 162 table leaves, 636 rows with
  a large building loss, about 194 with a parseable address, 19 matching a
  page, 4 published after the age and parity checks: 665 Minna, 146 Waverly
  Place, 2386 Mission, 1101 Grant. Learned: the sideways tables need the
  column-isolation trick above; the yield is low because so few 1907-10
  buildings with a big fire still stand.)
