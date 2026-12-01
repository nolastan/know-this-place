# Reader brief: Daily Pacific Builder, autumn 1908, "Building Contracts"

You are transcribing San Francisco recorded building contracts from microfilm page
images of the *Daily Pacific Builder*, Internet Archive item `dailypacificbui91908fwdo`.
The OCR is unusable for these columns; you read the IMAGES (with the Read tool).

## Getting the images
- Leaf N full resolution (about 8700 x 7600 px, a two-page spread, grayscale):
  `curl -sL -o nN.jpg https://archive.org/download/dailypacificbui91908fwdo/page/nN.jpg`
- A small overview to locate columns: `.../page/nN_w1000.jpg` (scale ~1/8 of full).
- Crop with ImageMagick `convert`, e.g.
  `convert nN.jpg -crop 720x1450+X+Y -normalize -gamma 0.7 out.jpg`
  Keep every image you Read at most ~1500 px on its long side (larger images are
  shrunk and become unreadable). Column text is small: do NOT downscale crops.
  Tune -normalize / -gamma / -level per leaf; some leaves are faint or burnt at the edges.
- PIL is broken in this container; use `convert`/`identify`.
- Work ONLY in your own directory (given below); never write elsewhere except your output file.

## What is on the leaf
The section "Building Contracts" opens with an index table (No., Owner, Contractor,
Amount) listing every contract number in that issue, then one numbered paragraph per
contract, e.g.:

    (4813.) Guerrero E 100 N 16th, 25x100.
      All work for two-story frame cottage.
      Owner.....[name]
      Architect.....None.
      Contractor.....[name], [address]
      Filed Sept 21. Dated Sept 18.
      [payments...]
      Total cost, $2950.

Paragraphs run down several columns and can continue on the next leaf (N+1) or on
the other page of the spread. Use the index to make sure EVERY number listed is
transcribed exactly once, and use the index's contractor and amount as a check on
your reading. "(Correction)" paragraphs reprint an earlier number with corrections:
transcribe them too with "correction": true. Small jobs may say "Day's work".
Some leaves also carry other lists (permits, liens, completion notices): ignore them.

The issue date: read it from the running head/masthead (top strip of the pages, e.g.
"SAN FRANCISCO, ... OCTOBER 12, 1908"); if not on this leaf check N-1 / N+1.
Known anchors: n82 = 24 Sep 1908 (contracts 4813-4841); issues are about every 4
leaves; contracts are filed a day or so before the issue date.

## Output: one JSON object per line, appended as you go
File: your output path below. After each contract, append a line:

{"item":"4813","leaf":86,"issue_date":"1908-09-25","correction":false,
 "location":"Guerrero E 100 N 16th 25x100",
 "work":"All work for two-story frame cottage",
 "owner":"private",
 "architect":null,
 "contractor":"W. W. & A. M. Yager",
 "contractor_at_owner_address":false,
 "filed":"1908-09-21","dated":"1908-09-18",
 "cost":2950,
 "uncertain":["cost"],
 "note":"short note on anything doubtful (never a private person's name)"}

Rules for fields:
- location: exactly as printed (street, compass side/direction, offsets, lot size),
  keep the print's abbreviations and feet.inches like "137.6". Corners: "Hyde and Jackson NE ...".
  If the location is unreadable, put null and say so in note.
- owner — PRIVACY, a hard rule: if the owner is a private individual (any personal
  name, husband-and-wife, "Mrs. X", two surnames with nothing showing a firm), write
  exactly "private" and NEVER write the name anywhere (not in note either). Write the
  name only for a firm, company, corporation, church, society, lodge, school,
  hospital, institution, or public body (e.g. "Hibernia Savings & Loan Society",
  "Roman Catholic Archbishop", "City and County of San Francisco"). Estates and trusts
  ("Estate of ..."), "et al": write "private". Firms named "X Estate Co." are firms.
- architect: the name, or null for "None"/blank.
- contractor: the name without its street address. If the contractor is the same
  private person as the owner ("Owner", "Day's work by owner", or the same name),
  write "(owner)". If the contractor is a private-looking person whose printed
  address is the same as the owner's address, write the name and set
  contractor_at_owner_address true. "Day's work" → "Day's work".
- cost: the Total cost as an integer of dollars, or null.
- filed / dated: ISO dates (year 1908 unless printed otherwise), null if absent.
- uncertain: list of field names you could not read with confidence. Do not guess
  silently: a doubtful digit in a street number or offset goes in uncertain.
- Never invent. If a field is not printed, null.

When all your leaves are done, append a final line:
{"_summary": true, "leaves": [...], "items_read": N, "items_in_indexes": M,
 "missing": ["4xxx", ...], "notes": "leaf problems, faint areas, etc."}

Then reply briefly: leaves done, issue dates found, item range, count, missing items.
