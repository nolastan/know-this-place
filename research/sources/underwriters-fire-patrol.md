# underwriters-fire-patrol — Underwriters' Fire Patrol annual reports (primary)

> **Research dossier.** Rules: [../AGENTS.md](../AGENTS.md) · traps:
> [../LESSONS.md](../LESSONS.md) · register:
> [../SOURCES.md](../SOURCES.md) · cited on pages by the source id
> `underwriters-fire-patrol-<report year>`, e.g. `underwriters-fire-patrol-1910`.
>
> - **Kind:** insurers' fire-patrol annual reports (scanned, Internet Archive) · **Tier:** primary · **Status:** open
> - **Search-invisibility:** high — the fire tables are printed sideways and the OCR of them is noise; only the street index at the back is legible.
> - **Coverage:** the 1907-1910 volume's fire tables (162 page images) swept for large building losses; everything else unread.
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
  (1909), n277-323 (1910).
- **How to get at it:** `/mnt/project-files/fire-patrol/`: `prep.py` fetches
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

- **Verified:** 2026-11-29 (1907-1910 volume: 162 table leaves, 636 rows with
  a large building loss, about 194 with a parseable address, 19 matching a
  page, 4 published after the age and parity checks: 665 Minna, 146 Waverly
  Place, 2386 Mission, 1101 Grant. Learned: the sideways tables need the
  column-isolation trick above; the yield is low because so few 1907-10
  buildings with a big fire still stand.)
