# Reader brief: Edwards Abstract, 1907, "Building Contracts"

Read [BRIEF-1906.md](BRIEF-1906.md) first: everything in it holds — the
item, the image URLs, cropping, the output line, the privacy rule — except
what follows.

- **Year.** The contracts are 1907 (`dated` year 1907 unless printed
  otherwise; "Dec 28, 06" is 1906).
- **Leaves.** Image n = the OCR's page index − 1; the hint files are already
  numbered by image (the page index's offsets are **characters**, not bytes:
  slicing the decoded text, not the gzip's bytes, is what lines up). Your
  leaves are the ones the OCR found a "BUILDING CONTRACTS" heading or a run of
  "contractor" lines on. Transcribe only issues in the run's date window: the
  May–December run took **2 May 1907 or later**; the January–April run took
  **2 January – 1 May 1907** (31 December 1906 and earlier are the 1906
  batch).
- **Where the section sits.** Under MISCELLANEOUS PAPERS, usually in the first
  one or two columns of the leaf after the front page. The masthead with the
  issue number and date is on the front page, normally one or two leaves
  before; take `issue_date` from it (look at the overview of N-1 and N-2). The
  same page also prints **ACCEPTANCES** (notices that work was completed),
  liens, chattel mortgages and lis pendens: ignore all of them. Read only the
  Building Contracts paragraphs.
- **The heading is sometimes missing from the OCR.** If two of your leaves
  are more than five apart, look at the overviews between them, including the
  gap up to the end of the range your prompt gives you (the next reader's
  first leaf); the last reader looks on to the end of the window. Check each
  issue's masthead date runs on from the one before with no weekday missing
  (no issue on Sundays or holidays).
- **The 1907 paragraph** has no payment schedule: date — owner, with
  contractor, architect — work on location for $cost. Some also print the
  street number ("No 158 Julian av"): keep it inside `location` as printed.
