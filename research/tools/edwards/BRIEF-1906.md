# Reader brief: Edwards Abstract, June–December 1906, "Building Contracts"

You are transcribing San Francisco building contracts recorded after the 1906
earthquake and fire, from page images of *McCord's Edwards Abstract from
Records*, Internet Archive item
`mccords-edwards-abstract-from-records_1907-12-30_no-4539-no-5015`
(issues of 5 June 1906 – 30 December 1907). You read the IMAGES with the Read
tool. An OCR text of each assigned leaf is given as a hint file: it finds the
entries and is often right, but its digits, names and lot dimensions are not
to be trusted — every field you write must be what the image shows.

## Getting the images
- Leaf N at full size (about 3080 x 4220 px, one page, four columns):
  `curl -sL -o nN.jpg https://archive.org/download/mccords-edwards-abstract-from-records_1907-12-30_no-4539-no-5015/page/nN.jpg`
- An overview: `convert nN.jpg -resize 1000x nN_s.jpg`, then Read it to find
  the heading **BUILDING CONTRACTS** (June 1906: **BUILDERS CONTRACTS**), under
  MISCELLANEOUS PAPERS, and the columns it runs down.
- Crop a column at full size, e.g. `convert nN.jpg -crop 800x1300+X+Y +repage -normalize nN_c1.jpg`
  (X and Y are about 3.08 x the overview's pixel positions). Keep every image
  you Read at most ~1400 px on its long side, and never downscale a crop you
  read text from. Overlap crops by ~60 px so no line is lost.
- PIL may be broken; use `convert` / `identify` (ImageMagick).
- Work ONLY in your own directory; write nothing anywhere else except your output file.

## What is on the page
Each issue is a few leaves: the front page carries the masthead with the issue
number and date (e.g. "4561 MONDAY, JULY 2, 1906"). The building contracts sit
in MISCELLANEOUS PAPERS, usually on the front page or the leaf after it, and
may run down several columns and on to the next leaf (N+1): follow the section
to its end, which is the next heading (NOTICE OF SALE OF STOCK, ATTACHMENT,
LIENS, ...). Each contract is one paragraph, e.g.

    Sept 26, 06—Dennis Daly owner, with E Kjolaas contractor, architect M J
    Welsh—To erect a 1-story frame bldg on S Clementina 250 E 9th E 25 x S 75, $2250

    Sept —, 06—Same owner, with Edmund Grundy contractor, architect same—
    Plumbing, sewering and gasfitting for same, $6700

In June–July 1906 they are longer (payment schedule, bonds, limit): read the
total ("Total $6570"). Ignore other sections (deeds, mortgages, liens,
notices of completion or acceptance, leases).

If two of your assigned leaves are more than 5 apart, look at the overview of
the leaves between them: an issue whose contracts the OCR missed may be there.
Never transcribe the same paragraph twice (a section continuing onto N+1 when
N+1 is also on your list: read it once, under the leaf it is printed on).

## Output: one JSON object per line, appended to your output file as you go

{"item":"3","leaf":301,"issue_date":"1906-09-27","dated":"1906-09-26",
 "correction":false,
 "location":"S Clementina 250 E 9th E 25 x S 75",
 "work":"To erect a 1-story frame bldg",
 "owner":"private",
 "architect":"M J Welsh",
 "contractor":"E Kjolaas",
 "contractor_at_owner_address":false,
 "same_as_above":false,
 "cost":2250,
 "uncertain":[],
 "note":""}

- item: the paragraph's sequence number on that leaf, "1", "2", ... in reading
  order (columns left to right, top to bottom). leaf: the image number N it is
  printed on.
- issue_date: the issue's date from its front-page masthead (ISO). dated: the
  date that opens the paragraph (ISO, year 1906 unless printed otherwise; a
  blank day "Sept —, 06" → null and say so in note).
- location: exactly as printed after "on" (side, street, offsets, lot size,
  "bet X and Y", "NW 22nd and Mission 112-6 on Mission by 125 on 22nd"); keep
  feet-inches as printed ("137-6"). For "for same" / "on same" / "for above"
  paragraphs, copy the location of the paragraph it refers to and set
  same_as_above true. If unreadable: null, and say so in note.
- work: the printed work, verbatim in short ("All work except plumbing ... for
  a 3-story frame and iron bldg", "Plumbing, sewering and gasfitting").
- owner — PRIVACY, a hard rule: if the owner is a private individual (any
  personal name, "Mrs X", husband and wife, "Same owner" after a private one,
  estates, "et al", trustees of a person), write exactly "private" and NEVER
  write the name anywhere (not in note either). Write the name only for a firm,
  company, corporation, bank, church, society, lodge, school, hospital, hotel
  company, institution or public body ("Palace Hotel Co", "Roman Catholic
  Archbishop of San Francisco", "Hibernia Savings and Loan Society").
- architect: the name, or null ("architect same" → the name from the paragraph referred to).
- contractor: the name; "owner" / "day's work by owner" → "(owner)". If the
  contractor's printed address is the same as a private owner's, set
  contractor_at_owner_address true.
- cost: the total as an integer of dollars, or null.
- uncertain: field names you could not read with confidence. A doubtful digit
  in an offset, lot size or street number goes here. Do not guess silently.
- Never invent. If a field is not printed, null.

When all your leaves are done, append one final line:
{"_summary":true,"leaves":[...],"items_read":N,"issue_dates":[...],"notes":"leaves with no contracts, faint areas, missed sections found"}

Then reply briefly: leaves done, issue dates, count, problems. A private owner's name appears nowhere — not in the output, the notes, the summary or your reply; refer to one as "a private owner".
