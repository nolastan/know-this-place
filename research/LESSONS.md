# What we've learned the hard way

Cross-cutting lessons that cost a session or a correction. Source-specific ones
live in the dossiers. **Add to this list** whenever a run discovers something a
future run would otherwise repeat — that is what makes this module improve
rather than just accumulate.

This is a register, not a document to read front to back. Grep it for the thing
you are about to do — `--overlap`, `condominium`, `privacy filter`, `renumber`,
`pdftotext`, `manifest` — before a run, and again when a run surprises you. The
rules that bind every run regardless are in [AGENTS.md](AGENTS.md); the
procedure is in [RUNBOOK.md](RUNBOOK.md).

---

- **A script outside the repo is gone by the next session — commit it under
  `research/tools/<source>/`.** 58 dossiers point at `/mnt/project-files/...`
  for the sweep or curate script their run used; cloud sessions have no such
  mount, so the 2026-12-17 Coast Review run rebuilt its sweep from the
  dossier's prose. Commit the script beside `tools/dpb/` and `tools/edwards/`,
  with its usage in a docstring, and name that path in the dossier.

- **A record written after 1909 gives a modern number for an old fact; say so
  with `extra.record_date`.** The HABS reports (1958-2020) date buildings to the
  1850s-1880s, and `resolve_eas.py` refused 20 of 145 findings under the
  renumbering guard until each finding carried the report's year. Set it from
  the document, never from the fact. The same run: a documentation report made
  to mitigate a demolition describes a building that is gone, so its retired
  address resolves through the record's own block and lot in `acdm-wktn` to the
  replacement's parcel, as `site history`.
- **The loc.gov JSON API is behind a Cloudflare challenge; the `tile.loc.gov`
  files are not.** Space listing requests 20-25 seconds apart, save each good
  page as it arrives (a retry loop overwrote one), and fetch PDFs from
  `tile.loc.gov` directly. Do not route around the challenge through someone
  else's machine.

- **A source read live off the web can still end up with zero findings files,
  and that's a gap, not a valid skip.** `argonaut-sfhs`, `celebrity-residence-guides`
  and `spur-popos-guide` all reached pages with no `research/findings/<id>/`
  directory, so nothing recorded which passage justified which fact and
  `check.py --stats` could not count them. Rebuilding them from the pages was
  a run of its own (#422), and `check.py` now fails an `open` or `done` source
  with no findings file. *Write the findings file even for a three-fact pass
  read straight off a web page.* How the rebuild went, for the next one: trace
  every page fact by the source id it cites (pages cite an article-level id
  like `argonaut-vol31-no2-winter2021-montesano` or a local one like `res-spur`,
  not the register id, so grep for both), then take every place the dossier's
  `Verified:` lines name as checked; where a dossier counted places it never
  named, say so in `coverage.remaining` rather than inventing them.
- **Rebuilding the chain of custody audits the citations, so re-read the
  source.** Re-reading the SPUR guide to rebuild its findings showed that one of
  the two page fields citing it, the 101 California plaza's designer credit,
  isn't in the guide at all: the credit names a renovation the guide predates,
  and the page already cited the firm's own project page. The same pass turned
  up two public spaces the city's current inventory no longer lists, and a
  celebrity-guide address whose missing page had no recorded reason (it is a
  condominium unit). *Reconstruct from the source, not from the dossier's
  prose alone: the prose says what the last pass meant to publish, and only the
  source says whether it supports what shipped.*

- **An acquisition file describes what was cleared; ask the roll what survives
  before reading it.** The Redevelopment Agency's 1955 Parcel Appraisal Reports
  (sfra-property-summaries) are 1,388 pages of typed, dated building
  descriptions, and not one of the buildings stands: the Agency appraised what
  it was buying, and what it bought it cleared. Thirty minutes of OCR and a
  regex pass found that out; one query would have. *For any file about
  acquisition, condemnation or clearance, first list the parcels on its blocks
  whose roll year predates the file (`wv5m-vpq2`, `starts_with(parcel_number,
  '<block>')`), then search the corpus for those parcels' EAS numbers only. If
  none is there, record a zero batch with that reason and move on.*

- **In an agency's appraisal file, the comparable sales are the part that
  survives.** An acquisition appraisal describes a building the agency bought
  and cleared; a comparable-sales sheet describes one it did *not* buy, often
  outside the project area, typed with address, block and lot, lot size, deed
  date, price and year built. In the Yerba Buena items, the only fact of 262
  pages that reached a page was a comparable sale (265 Third Street, 1961).
  *In any redevelopment or condemnation file, read the comparable sales first
  and the subject appraisals resolution-first.* A comparable sale names its
  grantor and grantee: take the building, the date and the price, never the
  private parties.

- **In a redevelopment area a surviving street number is not a surviving
  building.** The Redevelopment Agency cleared lots in the Western Addition and
  then moved Victorians onto them in the 1970s, so an address with an EAS
  record and a roll year of 1900 can hold a different house from the one a
  1925 permit or a 1962 survey describes there: 45 Beideman holds a house from
  848 Octavia, 1840 Eddy one from 751 Turk, 1712 Fillmore one from 1690 Post.
  The resolver cannot see this; its "re-lotted" lines are the nearest warning.
  *Before publishing a pre-1975 fact on a re-lotted parcel in project areas A-1
  or A-2, look for a move: the page's own record, the National Register
  nomination, or the captions in
  [sources/sfra-property-summaries.md](sources/sfra-property-summaries.md).*

- **A book-length source is small enough to scan programmatically for every
  numbered address in one pass, instead of sampling sections by title.**
  `hittell-1878` (245 numbered sections, ~930 KB of OCR text) had only 6
  sections read after two prior passes; joining the whole text into one string,
  stripping running headers/footers, and searching for a 1–4 digit number
  within ~20–45 characters of a known San Francisco street name found every
  numbered address in the book in one script, and confirmed nothing else in
  the other ~239 sections was worth a manual read. The same trick works for any
  single-volume secondary source small enough to fit in a session — no reason
  to guess from section titles which ones might carry an address when the
  whole text can be checked directly.

- **`loc.gov` item pages return a Cloudflare challenge to a plain fetch, and
  the Internet Archive often holds the same public-domain scan.**
  `www.loc.gov/item/<id>/` is unusable for automated retrieval even though the
  work is public domain; `archive.org/advancedsearch.php?q=title:...` finds
  the same title, and `archive.org/download/<identifier>/<identifier>_djvu.txt`
  (following the redirect) gives the full OCR text directly. Try Internet
  Archive before treating a Library of Congress item as `needs-human`.

- **A folder with no index page can still be listed: ask the Wayback
  Machine.** OHP posts nomination drafts under one path with no listing and
  no naming rule, and guessing names found four of eleven. The CDX API
  (`web.archive.org/cdx/search/cdx?url=<host>/<path>/&matchType=prefix&fl=original&collapse=urlkey`)
  returned every file ever captured there in one call. *Before concluding a
  document has no route, list its host's folder through the CDX.* And check
  what came back, not the status: OHP answers a retired file with HTTP 200 and
  a one-page placeholder PDF, and the recent Wayback captures are that same
  placeholder — page count and byte size are the tell
  ([sources/nrhp-nominations.md](sources/nrhp-nominations.md)).

- **A page's `source` can be a list, and a tool that assumes a string
  crashes on it.** REFERENCE.md lets one timeline item cite several records
  as a list; `check.py --overlap` and `--landed` both died on the first page
  that did (`unhashable type: 'list'`) and are now fixed. *Anything new that
  reads `historical_record[].source` has to take both shapes.*

- **`--overlap` is blind to the pages the same run is about to seed, and a
  seeded page is not a blank one.** The scan compares findings against pages *on
  disk*, so on a route-B run — where the resolver's manifest feeds `seed-list` —
  every new page reports clean, and then `seed_pages.py` fills it with whatever
  the citywide surveys already say about that parcel. One batch wrote four
  construction dates onto four freshly seeded pages that had arrived carrying the
  same building names and years from a neighbourhood survey. **Run
  `check.py --overlap` twice: once before you decide what to write, and again
  after `seed-list` has created the pages.** The second run is the one that sees
  the duplicates.

- **Most facts about a demolished building land on the page of the thing that
  replaced it, and a flat sentence then describes the wrong building.** A
  finding resolves on a street number, and the number outlives the building. Say
  "the Robins Building was built to the design of T. Paterson Ross" on a parcel
  the assessor dates 1987 and the page has just told a reader that the 1987
  tower is a 1907 brick building. The check is one comparison — the parcel's
  `year_built` against the fact's date — and the fix is a frame, not a decline:
  *stood here until*, *then on the corner*, *a building then standing here*.
  These are usually the best facts a page has, because a building that is gone
  is exactly what a reader cannot find anywhere else. `check.py --overlap` now
  runs the comparison as its fifth scan; measured across every findings file on
  disk it flags 612 of 9,080 published findings, so it is a real backlog and not
  a quirk of one source.

- **A table in a scanned report is worth taking only if its columns survived the
  OCR with their rows.** Three reports in one batch printed the same downtown
  survey as a table of address, building name and rating. Two came through
  aligned; the third dumped its rating columns into the text layer in a heap
  after the names, and three of its apparent alignments were wrong when checked
  against the two that were right. **Read the names and numbers off a scrambled
  table and refuse its values** — a name tied to a street number is legible even
  when the row is not, and it is often the part no other source supplies. The
  tell is cheap: find one row whose value you can verify elsewhere, and check it.

- **A proposal in a source is not an event.** Environmental reports, permits,
  planning applications and rezonings all describe what is *about to* happen, in
  the future tense, and the tense is the whole difference. A demolition
  described as a plan is a **site-history** finding dated to the year the record
  saw the building standing; it becomes a demolition finding only when some
  record states it in the past tense. The corroboration can come from a
  neighbouring project's later report, which is how three of this module's
  demolitions were confirmed.

- **A catalogue filter is a claim about the source, and nobody checks it after
  the first run.** The 789 environmental review documents were split into "titled
  by street address" and "titled by project or area" on one rule — does the title
  begin with a digit — and four batches then treated the 172 as the whole of the
  addressed material. They were about half of it. **162** documents describe
  exactly one site in exactly the same way and are titled after the developer's
  project (*Russ Tower*, *One Sansome*, *Neiman-Marcus department store*), and
  **50** more print the address in the middle of the title (*Case No. 2003.0273E :
  46 Geary Street*). The filter had become a description of the source, and the
  best unread material in the collection was sitting on the far side of it.
  **Before a second batch, run the opposite of your filter over the catalogue and
  read fifty of the titles it returns.** It costs one regular expression; here it
  found 212 documents of the kind already being mined.

- **A batch is a unit of reading, not a unit of the source's own filing.** The
  DigitalSF archive ends in a long tail: 36 catalogued collections holding
  between one and nineteen addressed records each. Read as the archive files
  them, that is 36 findings files, 36 register lines and 36 dossier entries for
  188 candidate addresses, and a queue no session would ever choose to start.
  Read as one batch it is a single afternoon. **When the next unit the source
  names is far smaller than a session, take the whole remainder instead** — and
  where the tool assumed one unit per run, make it take a set. The cost of that
  change was one function argument; the cost of not making it was a source that
  could never be finished. The same shape will turn up wherever a source has a
  head of large units and a tail of tiny ones.

- **A published fact with no findings file is invisible to every count this
  module keeps.** Ten pages were carrying facts from six Corbett Heights
  newsletter issues while the dossier, the register and `check.py --stats` all
  recorded those issues as unread — the pass that published them wrote no
  findings file, so nothing on disk connected the pages to the source. The next
  run re-read the issues, re-extracted sixteen facts that were already on their
  pages, and only caught it because `--overlap` flagged three of them by
  wording. **The findings file is not paperwork for the pages; it is the only
  record that the reading happened.** A run that publishes without writing one
  has spent a session and left the module believing the work is still to do.
  Before extracting from any batch, grep `san-francisco` for its citation
  label — a source that has published before may already have reached the
  pages you are about to write.

- **A page's dated entries cite a source by an id into the page's own `sources`
  array, and nothing was checking that the id resolves.** A publishing pass that
  mints per-issue ids (`corbett-heights-neighbors-jun26`) for a source the page
  already cited can rename an id out from under an existing entry, or drop the
  entry the existing record depended on. The citation then renders as nothing
  and `validate.py` still passes, because the HTML is exactly what the renderer
  produces from the broken `data.json`. `check.py --landed` now fails on it.
  **When a page already cites a source you are adding to, reuse the id it has
  and give the new issue a suffix — never reassign the bare id.**

- **Identical extraction output across many files means you extracted a
  wrapper, not the documents.** 43 of SF Planning's 81 DPR 523 survey PDFs are
  **Adobe PDF Packages**: the outer PDF is a one-page "install Adobe Reader"
  notice and the real documents are *embedded files* inside it. `pdftotext`
  returned the same 621 characters for all 43, and a bulk pass that only counted
  bytes would have recorded 43 documents read and nothing found. `pdfdetach
  -list` / `-save` got 553 per-address forms out of them. The general rule is
  cheap and catches this whole family — a portfolio, a redirect page, a
  cookie wall, a "your download will begin shortly" shell: **after any bulk text
  extraction, count the distinct outputs.** If N files produced far fewer than N
  distinct texts, you have not read the corpus.

- **A finding's `date` is the date of the *fact*; the renumbering question is
  about the date of the *address*.** They are usually the same and for a modern
  survey of an old building they are a century apart. The Market & Octavia DPR
  forms were written in 2006, in 2006's street numbers, about buildings put up
  in the 1880s — and `resolve_eas.py`'s pre-1910 guard refused 200 of 473 of
  them for a renumbering that had already happened long before the surveyor
  wrote the address down. When a source's addresses are contemporary with the
  *reading* rather than the *event*, say so before resolving, and check the
  guard's exemption applies. The fix was to exempt records that print their own
  assessor block and lot, which is the guard's own stated condition.

- **A field shared by many records is about the batch, not the record.** The
  Lee Sims photographs carry a `500$a` "Photographer's notes" that reads like a
  per-item address — *160 October 1970, 700 block Howard Street, Jim's General
  Merchandise, 789 Howard; Imperial Hotel; Panama Hotel* — and **385 of its 431
  instances are on a note shared by more than one record**, because it describes
  a 36-frame roll and is attached to all 36 frames. Read per-record it puts every
  building on the roll at every other one's address. The same shape turns up as a
  folder title in an archive, a header row repeated down a scanned table, and a
  volume-level note in a finding aid. **Before using any metadata field as an
  address, count its distinct values against the record count.** Roughly one
  per record means someone wrote it about that item; far fewer means it belongs
  to the roll, the folder or the accession.

- **A modern geocode attached to an old record locates the camera, not the
  subject.** SFP 169's donor appended a street address to 549 of 918 slides —
  *"SF Opera House from Franklin. 406 Franklin St"*, *"Elevated View Opera House
  & War Memorial. 1390 Market St"* — and those name the viewpoint, not the
  building in the frame. Where the same note also states a number in its own
  prose the two disagree about as often as they agree: 2324 against 2330
  Chestnut, 230 against 250 Brannan, 581 against 553 Buckingham. It is the most
  seductive shape this module meets, because a geocode always resolves: it is
  well-formed, it is current, and EAS confirms it. **Treating it as the address
  would have produced about 300 confidently wrong findings in a collection whose
  honest yield is 21.** The rule that survives: a coordinate or address supplied
  *by the digitizer* is provenance about the scan, and only a number stated by
  the record's own describer is a claim about a building.

- **A quoted title, a model number and a background landmark all parse as street
  addresses.** `"200 Years of Resistance" on Uganda Liquors` yielded *200 Years
  Street*; *Sikorsky HH-52A Seaguard* yielded *52A Seaguard*; *"a construction
  crane in the middle of the street. 555 Market in background"* put a photograph
  of Market Street on a skyscraper's page. Each is the same failure as the
  footnote-marker trap already recorded below — **a number next to a capitalised
  word is not an address, it is a shape** — and each is cheap to guard once
  named: strip quoted spans the way parentheses are stripped, refuse a number
  whose left-hand neighbour is a hyphen, and check for a qualifier **after** the
  number as well as before it.

- **Privacy binds on `raw.text`, which is committed, not only on the page.** A
  collection can be a buildings source and a privacy problem at once: SFP 125's
  addressed half names South of Market hotels by street number, and one of the
  same captions reads *"[name withheld] room in Daton Hotel, 175 3rd Street,
  personal items atop dresser next to sink"*. The publication filters never see
  it, because it never reaches a page — and it is in the repository anyway.
  Redact the record's own personal-name subject headings out of the quoted span
  when the finding is written, and refuse to carry a free-text archival note
  into the findings file at all where that note is a donor's or a photographer's
  prose about who is in the frame. The citation URL is a better audit trail than
  a verbatim caption, and it carries nobody.

- **A pre-1909 address that resolves cleanly is the module's most convincing
  wrong answer.** The 1909 renumbering moved street numbers across much of the
  city, and an EAS join cannot see it: the number exists today, it sits on a
  parcel, and the resolver reports a clean match for a building that may be a
  block away or a century newer. SFP 162 published 42 such findings before the
  audit caught them, and **36 of the 42 sat on a parcel whose building the
  assessor dates after the photograph** — one by 122 years. The cheap test is
  the roll: a photograph older than the building under it is a resolution to
  distrust, whatever the join said. `resolve_eas.py` now refuses any address
  dated before 1910 and says what would unblock it — a cross street, a block
  face, a lot dimension — so the refusal is mechanical rather than a thing the
  next auditor has to think of.

- **An alias maps a street's name, never its direction.** `--alias
  DOUGLAS=DOUGLASS` is a spelling; `--alias 'BUENA VISTA WEST=BUENA VISTA'` is
  not. EAS keeps a post-direction in `address` rather than in `street_name`, so
  collapsing it files the finding on the wrong street and seeds a second page
  for a building that already has one. Check what EAS actually holds in each
  field before inventing an alias.

- **A report that reads the page cannot tell your work from the last run's.**
  `check.py --report` counted a page's current `unknowns` and
  `building.completed_conflict` as the batch's own, so a digitalsf batch that
  stated no conflicts at all opened its PR claiming five conflicts and four
  disputed dates — all of them written months earlier by the context-statement
  runs that had already documented those same buildings. The columns now
  subtract what the page held before this batch's commits touched it, the way
  *Pages created* and *Pages edited* already did. **Any per-batch count taken
  from a page's current state is wrong on a page two sources have touched**, and
  the more thoroughly the site is documented the more often that is every page.

- **A `description` warning is not a page defect until you check the page.** The
  source-voice sweep looked like 571 descriptions to rewrite and 571 pages to
  re-render. It was 571 descriptions and **69 pages**: the rest were either
  declined, or published into a *structured component* rather than prose — the
  1990 UMB batch put all 343 of its into `historic_survey`, so its wording never
  reached a page at all. **Size a description sweep by grepping the target pages
  for the offending sentence, not by counting the warnings.** The two numbers
  differed by eight-fold here, and the difference is the whole cost of the job.
- **A phrasing check only catches the shapes its author had in front of them.**
  `SOURCE_VOICE_PASSIVE` listed *illustrated, pictured, depicted, reproduced* and
  missed *photographed as an example of the neighbourhood's flats* — nine
  descriptions, published, that read exactly like the four it did catch. When you
  fix a new shape of a known slip, **add it to the pattern in the same commit**,
  or the next run rediscovers it by eye.

- **A parcel's page is not always at a number the finding names, and both the
  resolver and the publisher can get this wrong in opposite directions.** The
  site keeps one page per parcel, at the number the assessor files it under, so
  a corner building addressed on two streets has its page on whichever street
  the assessor chose. `resolve_eas.py` forms `resolution.path` from the
  finding's own number, which is right until the page turns out to live at the
  other address. **28 SFP 23 findings said `published` with a path no page has
  ever occupied** — every one had actually landed, on the parcel's page one
  street over — and **eight UMB findings were declined outright with "no page
  was seeded for it"** while that same page sat there the whole time. The
  question to ask is never "is there a page at this path" but "does this parcel
  have a page"; `check.py` now asks it, and fails a published finding whose
  path has no `data.json`, naming the page the APN does have.

- **A point-placed address is settled by the block's number line, not by the
  parcel's range field.** Where EAS carries no parcel for an address the
  resolver places it by point, and EAS points sit centimetres from a boundary.
  The available test used to be sf-parcels' `from_address_num`/`to_address_num`,
  which fires on 61 of 582 point placements and is wrong about 46 of them,
  because that field is routinely narrower than the numbers a parcel holds.
  Reading all 61 found the test that held every time: **another parcel holding
  a number between the address and the parcel the point chose.** Nothing in
  between, 35 of 35 correct; something in between, 13 of 13 the neighbour or
  further. It is blind on a stretch EAS joins no parcel to, and `report` says
  so rather than reporting a clean bill.

- **A wrong placement can seed a page under an address its parcel does not
  carry.** `seed_pages.py` takes the manifest's lowest number as the page's
  own, so a point that landed on the wrong parcel does not just misfile a fact
  — it can name a building. Parcel 0113023 is 287–289 Union Street to EAS and
  to the assessor, and had a page titled *265–289 Union Street* because one
  finding placed 265 there. **When you retract a placement, check whether the
  page it created is the parcel's own address**, and correct the page, not only
  the finding.

- **`seed_pages.py render <neighborhood>` sweeps the render backlog.** 969
  pages are grandfathered in `scripts/render-backlog.txt` because their HTML
  still carries hand-written prose the renderer would drop, and rendering a
  whole neighborhood to re-render your own two pages rewrites them too — this
  run silently replaced a hand-written description on 1640 Grant Avenue that
  way and caught it in `git status`, not in `validate.py`. **Render the page
  paths you edited, one by one.**

- **`--landed` reads `data.json`, and a page can hold a key the renderer does
  not know.** The Corbett Heights tree has a `building_history` object on eight
  Mars Street pages; those pages are hand-written HTML in
  `scripts/render-backlog.txt`, which is the only reason their events are
  visible. Writing that key onto a *rendered* page puts the fact in `data.json`,
  passes `--landed`, passes `validate.py`, and shows a reader nothing — six
  pages in one run. **After rendering, grep the rendered `index.html` for a
  phrase from each fact you wrote.** A key that is right on one page in a
  neighborhood is not thereby right on the next one.

- **A condominium hides behind a single EAS row.** The resolver defers a
  condominium stack, but it used to let one through when EAS carried the
  address on exactly one parcel — no siblings, therefore no stack. 655 Corbett
  Avenue is a 39-unit building of 1964 with one EAS row, and it seeded a page
  for flat 105. The roll knew all along: `property_location` ends in the unit
  designation, `AV0105`, where a whole parcel ends in `0000`. `resolve_eas.py`
  now reads that suffix and declines. Since #228 the building gets a page
  that lists its units, and each unit its own (`seed_pages.py condo`). The
  twenty-nine pages that were one flat are their buildings now, and 655
  Corbett Avenue has its page.

- **An archive that paginates by recency has no stable batch unit.** The
  Corbett Heights Neighbors newsletter shows ten or eleven issues to a page,
  newest first, so an issue slides from page 1 to page 2 as new ones appear.
  One run recorded its coverage as "page 1 of 5"; two months later the run that
  took "page 2" re-read the January 2026 issue and had to decline four facts
  already on pages. **Record coverage as a range of the source's own dates, and
  name batches the same way.**

- **"Published" is a claim about a page, and it can be false silently.** A
  publisher that sets `building.architect` only if the field is empty does
  nothing when the page already names the same person under another spelling —
  "Chris McKeon" against "Christopher Dennis McKeon" — and the finding is marked
  published anyway. Four entries in one run said published and had changed
  nothing. **After writing the pages and before closing the books, run
  `python3 research/tools/check.py --landed <findings-file>`**: it reports every
  published finding whose page carries neither its description nor a spec row
  naming anyone it records. Each one is a decline, or a description trimmed to
  the part the page lacked with `publish.note` saying so.

- **`--overlap`'s wording percentage is not the signal — the page is.** The
  score compares content words, so a one-line credit scores about the same
  against a page that already says exactly that as against a page that says
  nothing of the kind: "Designed by architect Louis Mastropasqua" scored 50% in
  both cases. Sorting by score and reading the top of the list misses the 40%
  duplicates and wastes time on the 60% originals. Dump each flagged page's
  existing `historical_record`, `building` and `sources` in one pass and decide
  from that — on a citywide batch over a well-surveyed neighbourhood it is the
  difference between 98 correct declines and a page that says the same thing
  twice.

- **A PDF's thin text layer is not the document's yield.** `pdftotext` returned
  841 lines from the 2004 sexual-identity subcultures statement and none of them
  were its two densest pages: both appendices are scanned images, and between
  them they carried 160 of the document's 188 findings. Nothing warns you — the
  appendix heading extracts, the table under it does not. **Run `pdfimages
  -list` over any page whose extracted text looks like a heading with nothing
  after it**, and read the image with `pdftoppm -r 400 -png -x -y -W -H` to crop
  a column at a time. A thin extraction is a hypothesis about the document, not
  a fact about it.

- **A demolished building is `rejected`, not `resolved`.** Its street number
  usually still resolves to a live parcel, and publishing against that parcel
  hangs the fact on whatever was built afterwards. Where a source marks its own
  addresses — the counterculture statement marks nearly every one `(extant)` or
  `(demolished)` — that marking outranks the resolver, which knows only that the
  number exists today. 18 of that document's 100 addresses were rejected this
  way, and every one of them would otherwise have become a page.

- **Read the table of contents before planning the read.** A *strategy* is not a
  *survey*, whatever list it is published on. The LGBTQ+ Cultural Heritage
  Strategy sits on SF Planning's completed historic-context-statements page, ran
  56 pages, and contains exactly one street number — in a photo credit. Chapters
  named for goals and recommended actions mean a policy document and near-zero
  yield; chapters named for property types, periods or a study area mean a
  resource document. Two minutes on the contents page sizes the run correctly.

- **An undated finding needs a spec row, not a timeline entry.** A page's
  timeline is ordered by date, so an entry whose date is `unknown` renders a row
  reading *unknown* above the 1930s. `building.architect`, `.builder`,
  `.developer` and `.name` all carry a credit with no year; nothing carries an
  undated garden, storefront detail or occupancy. **Decide which spec row will
  take an undated finding before you publish it, and decline it if none will** —
  the renderer will not stop you writing it into the timeline. The Modern
  Architecture statement wrote 92 of these before a render caught them, and the
  same defect was live on two pages from an earlier batch. `check.py` now fails
  the run on it; the backlog it was raised against has been swept.

- **In a born-digital PDF, a footnote marker manufactures street addresses.**
  `pdftotext` renders a superscript reference number inline, so a marker that
  falls at the end of a sentence runs straight into the next one and reads as a
  street number: "…popular spot for gay sex.537 Fifth Street was popular for
  cruising" yields *537 Fifth Street*, which does not exist. The LGBTQ citywide
  statement produced **eleven** such phantoms in 710 mentions — 545 Turk Street,
  908 and 909 Polk Street, 1054 Eighteenth Street among them — and several would
  have resolved cleanly in EAS and become confidently wrong pages, because the
  street is real and the number is plausible. **On any source with numbered
  footnotes, check the character before the number**: a lower-case letter, a
  full stop or a closing quote means the "number" is a reference marker and the
  words after it are a new sentence. The same collision invents institutions —
  "Eighteenth Street Services" became *1054 Eighteenth Street*.
- **The overlap tool compares wording; duplicates hide behind different wording.**
  `--overlap` scores text similarity, so it catches a paraphrase and misses a
  restatement in another register. Volume D–F of the professionals biographies
  had **20** findings flagged that way and **35 more** that were flagged only by a
  second scan: match the practitioner's **surname plus a date within two years**
  against every historical-record entry already on the page from another source.
  Almost all 35 were a prolific builder's work — Henry Doelger's Sunset model
  homes, the North Beach flat builders — already documented, house by house, by
  the neighbourhood survey devoted to that builder. **A citywide source about a
  person overlaps a neighbourhood survey about the same person almost
  completely**, and the neighbourhood survey usually says more. Run both scans
  before publishing anything organised by practitioner.
- **A hedge in the extractor's voice is a page naming its source.** Every
  research document hedges — *gives no year*, *records it as demolished*, *dates
  it 1929 in the list and 1923 in a caption* — and carrying that hedge into a
  `description` produces "The volume records…", which the runbook forbids in a
  page body. It reached **50 descriptions** in one run before a grep caught it.
  State the fact instead ("Since demolished", "Dated 1929, though 1923 is also
  given"), or drop the hedge and let `date_precision` carry it. **Grep every
  published description for the source's own noun — volume, statement, survey,
  report, archive — before you commit.**
- **An undated credit is not automatically a decline.** `building.architect`,
  `building.builder` and `building.developer` are components that hold a credit
  with no year, and a page can say who built it without claiming when. Decline
  only where no spec row fits either. Runs before this one declined undated
  credits as a class and threw away facts the page could have carried.
- **Ask what the page already says before you write, not after.**
  `python3 research/tools/check.py --overlap <findings-file>` compares every
  resolved finding against the historical record, hook and narrative already on
  its target page and prints the ones that repeat it. Two statements routinely
  cover the same buildings, so a citywide batch lands on parcels a neighbouring
  survey has already documented: the LGBTQ citywide run wrote 18 findings that
  restated what the page already carried — the Harvey Milk camera shop, the
  Twin Peaks Tavern windows, the Full Moon Coffeehouse — and one of them
  contradicted the page on a date the older entry had right. All of it was
  caught by hand at audit time, after the pages had been written and rendered.
  **Run it between `resolve_eas.py apply` and publishing.** It flags candidates
  for a decision, not errors: decline the duplicate, or trim it to the part that
  is new.
- **A scanned fixed-column table is a 2-D object. Read it from the word boxes.**
  `pdftotext -layout` reconstructs a table by guessing at whitespace, and on a
  scan it guesses differently on every page — the 1990 UMB survey's appendix
  lost every Block on one page, every street number on two others, and half of
  each year on a fourth. Line-based extraction found 1,179 rows; rebuilding rows
  and columns from `pdftotext -bbox-layout` word coordinates found 1,902 in the
  same 51 pages. Cluster words into rows by y, assign them to columns by x
  against the page's own header line, and anchor the column template on whichever
  header word the scan preserves best. *Sixty per cent more yield for an hour's
  work, on any table this project will ever read.*
- **A spreadsheet printed to PDF wraps its long cells upward.** The SoMa
  survey's results table (exported from Excel) bottom-aligns every cell, so a
  three-line note or district name sits on the two lines *above* its row's
  APN and on the row line itself — and a reader that hangs wrapped text on the
  row before attaches every note to the wrong building. Collect the lines
  between two APNs per column and give them to the *later* row. Check it on a
  row whose note names its own neighbour ("shares a lot with 531 Bryant").
  Two smaller traps in the same export: `pdftotext` repeats the "Low"/"High"
  header words into the first row of every page, and a street name too long
  for its column runs into the type column (`COLIN P KELLYST`,
  `COLUMBIA SQUST`) — the resolver reports both as "no EAS street", which is
  the cue.
- **A survey's age cutoff makes most of its rows nothing to publish.** 644 of
  the SoMa survey's 2,140 rows are buildings under fifty years old or vacant
  lots, carrying a boilerplate 6Z note and no ratings. Count them in
  `coverage`, but don't write them as findings: "too young to assess" is
  not a fact about a building. Of the rest, a 6Z or 6L finding goes on a page
  that already exists and seeds nothing, so seed only the parcels the survey
  found significant.
- **A parser that requires every column throws away good rows.** The same pass
  demanded a four-digit assessor block and silently dropped 200 rows on pages
  where that one column had not survived. Accept a row that still identifies a
  building, record each field's condition, and let the checks downstream decide
  what each column can be used for.
- **A street name that no longer exists reads exactly like bad OCR.** ARMY is
  Cesar Chavez Street and MONROE is Dashiell Hammett Street, and both look like
  scanner damage until the record's own assessor block is consulted — block 4324
  carries Cesar Chavez, and the parcel printed against "20 MONROE" is Dashiell
  Hammett 20–20. **On any pre-1995 source, resolve the street through the block
  before concluding the scan is at fault.**
- **A numbered street with no street type resolves to the Avenue.** San
  Francisco has both a Sixth Street and a Sixth Avenue, forty blocks apart, and
  a source that prints "665 6TH" has told you neither. The UMB ratings table
  sent seven South of Market buildings to the Richmond that way. Where the
  source states an assessor block, take the street type from that block's own
  parcels before resolving; it is the difference between a right answer and a
  confident wrong one, and nothing downstream catches it except the block check.
- **A run that regenerates HTML must check which pages were written by hand.**
  Re-rendering two bespoke pages in this run would have replaced a hand-written
  description, a sub-neighbourhood, a building type and two stat tiles with the
  seeder's defaults. The renderer is the default, not the authority: before a
  bulk re-render, diff one page of each kind, and hand-patch the ones that have
  drifted on purpose.
- **A run that stops at "resolved" leaves the worst possible state.** PR #114
  put 425 `sf-context-statements` findings onto pages and never marked the
  findings file. The next agent could not tell finished work from unstarted
  work, and closing the loop cost a full verification pass over 425 entries
  against 260 pages. *Mark the findings file in the same commit that edits the
  pages.* `check.py` now fails when a file has published entries and resolved
  ones with no decision recorded.
- **A duplicated status will eventually disagree with itself.** The findings
  schema used to carry a file-level `stage` alongside the per-entry statuses;
  PR #114's file said `stage: resolved` while its facts were on pages. Derived
  state belongs in the tool that derives it, not in the file.
- **Don't sample a corpus sequentially to estimate its density.** OAI-PMH and
  most archive APIs return records in accession order, so any prefix is one or
  two accessions rather than a cross-section. A `digitalsf` prospecting pass
  measured 1.2% on that basis and was wrong by more than threefold.
- **Read the field the archivist wrote in, not the one that is easy to parse.**
  `digitalsf`'s `269$a` collapses "between 1946 and 1951" to `1946`, and its
  `907$a` fuzzy-date flag catches only 115 of 298 imprecise dates. Trusting
  either promoted 183 estimates to firm years.
- **Check where a collection actually keeps its people before trusting a flag
  about them.** In `digitalsf` SFP 23 the `600`/`700` personal-name fields hold
  one corporate body and the actual people are in the titles.
- **A stale identifier loses records silently.** EAS carries retired APNs; a
  manifest built by looking EAS up on the active `blklot` drops those parcels
  with no error. Go via the number EAS actually carries.
- **Query coordinates at full precision.** EAS address points sit centimetres
  from their parcel boundary; rounding to six decimals moves enough of them
  across it to lose the parcel.
- **A frequency count over any commercial corpus surfaces the advertisers.** The
  top numbered address in a trade journal is a firm's own office; in Planning
  Commission minutes it is the Commission's own address. The usable material is
  in the long tail.
- **In a community paper the advertisement filter throws out the news.**
  `ocr_mentions.py` drops a window with a phone number, ZIP or hours, and any
  address in six or more issues. In the Visitacion Valley Grapevine that was
  8,065 and 753 of 10,382 mentions, and it took the community center, the
  library and the churches with it: every neighborhood item ends "call
  467-…", and the institutions printed most often are the ones the paper
  writes about. Read the dropped windows that carry a strong event word
  (opened, dedicated, demolished, renovated, moved, built, fire, anniversary),
  deduplicated on the words around that word — 240 more windows there, and
  the source of most of its best facts. *Also count the squashed spellings of
  the title's own main street before extracting* — "Leiand" was 1,455
  mentions — and pass them as `--alias`.
  *This pass is now `ocr_mentions.py --rescue`* (2026-11-23): it keeps a
  dropped window only when the event word is within 150 characters of the
  address — at the full window width, half of what the Noe Valley Voice's
  rescue returned was the next display ad's "grand opening".
- **A neighborhood paper prints its own streets with no type word.** "690
  Chenery", "1350 Ocean": `ocr_mentions.py` only counted an untyped name for
  the downtown streets in its built-in list, so the Glen Park and OMI papers'
  main streets — the addresses they print most — never became mentions. Count
  `<number> <Name>` with no type in the raw text before extracting and pass
  each street as `--untyped NAME`, beside `--alias` for the misspellings.
- **Ask readers for events, not addresses.** Fanning windows out to readers
  works (eight readers, 1,520 windows, under two minutes each), but a brief
  that admits "an institution based at the number" brings back every
  calendar venue and directory line: half of 293 candidates over the Glen
  Park and OMI papers were a library, school or church named with no event,
  all of them cut at merge. Keep occupancy only where the window says the
  institution *moved in, opened or was founded* there.
- **Readers fill a number the window doesn't print, and bring real-estate
  listings back as facts.** On the Potrero View (2,678 windows, eight
  readers) a fifth of 289 candidates were one of two things: a number taken
  from another issue or from the reader's own knowledge ("St. Gregory's at
  Mariposa and De Haro" became 500 De Haro), or a realtor's "built in 1987"
  for a private house. Both were cut at merge. *Put "the number must be in
  this window" and "a listing ad is an advertisement" in the brief, and cut
  any candidate whose note says the number came from elsewhere unless the
  institution's page can be found by name.*
- **A community paper reprints its own history.** Anniversary issues and
  year-in-review timelines restate events years later, so one event arrives
  from three or four issues, sometimes with a different number; merge to the
  earliest issue and say so, and read a retrospective's year from its list
  order only when the list says which year it is in.
- **A recorded range is the whole range.** `resolve_eas.py` used to look up only
  a finding's `street_number` whenever it had one, ignoring the
  `address_range_as_recorded` beside it. Every building whose low number has
  since been retired came back "no EAS record" — 550–590 and 731–799 Van Ness
  Avenue among them, both extant and both surveyed. The tool now expands the
  range whenever one is recorded. *If a record states a range, look up every
  number in it.*
- **A record that names its own parcel has already done the placing.** Where a
  range spans several parcels today, the tool declined — correctly, because
  choosing would be adjudicating. But a survey that prints `647/13, 14` has
  identified the parcel itself, and following that is reading the record, not
  deciding for it. `resolve_eas.py` now takes the parcel a finding's
  `extra.assessor_block_as_recorded` **and** `assessor_lot_as_recorded` name
  when it is one of the candidates, and says so in the method.
- **The nearest published page cannot pick the neighbourhood directory on a
  street that has no pages.** The resolver files a new page under the area of
  the nearest existing page; on Van Ness Avenue, which had three pages in the
  whole city, that scattered one corridor across five directories and put 1765
  California Street in `financial-district`. Where a street is that thin, file
  on the **analysis neighbourhood** the assessor and EAS give the parcel, and
  put the reason in `resolution.method`.
- **A lesson nobody can act on gets paid for twice.** The Van Ness run wrote
  down that the nearest published page cannot pick the neighbourhood directory
  on a street the site hasn't settled — and then left `resolve_eas.py` doing
  exactly that, so North Beach came back scattered across six directories and
  the paths would have been hand-patched a second time. *When a run discovers a
  rule, give the tool the switch that applies it.* `--area-from-nhood` and the
  `manifest` subcommand both exist because the knowledge was already in the
  module and only the tooling was missing.
- **A `conflict` is not always a conflict about the address.** `resolve_eas.py`
  read every `conflict` as a disagreement between two recorded addresses and
  printed `"290 Lombard Street" against "None"` into eighteen resolution
  methods. Most conflicts are a source disagreeing with itself about a *date*
  or a *name*; those resolve normally and the disagreement is the page's
  `unknowns` to carry. The branch now runs only when a second address is
  actually recorded.
- **A page the generator will not render is a hand-authored page.** Publishing
  in bulk means calling `seed_pages.render_html` over pages the run did not
  create, and some of them predate it — a source with no `query`, a field the
  renderer expects as a string. Writing `data.json` and letting the render blow
  up leaves the two files disagreeing, which the root AGENTS.md forbids
  outright. *Render first, write both files or neither, and list what has to be
  edited by hand.*
- **A condominium class code is not proof of a condominium.** `resolve_eas.py`
  and `seed_pages.py` both declined any parcel the roll class-codes
  `Condominium`, which is right for a unit stack and wrong for an old parcel
  that was condominium-mapped and never split. 11 Blackstone Court is one
  parcel, one EAS address, no sibling units and a roll build year of 1850 that
  corroborates the statement's circa 1851 — and it was refused a page twice, by
  two tools running the same weak test. Both now check the thing the rule is
  actually about: whether EAS puts the recorded numbers on more than one parcel.
  The Malloch Building's thirteen unit parcels and 2944 Jackson Street's two
  still decline. *Test the condition the rule exists to catch, not the field
  that usually accompanies it — and when two tools enforce the same rule, make
  the one holding the evidence decide and let the other honour it.*
- **A caption-versus-narrative date split has no fixed direction.** The
  Progressive Era styles pass established that where these statements print two
  years for one building, the caption is usually the assessor's roll leaking in.
  The Early Settlement Era statement reverses it: the Nightengale House is 1882
  in the landmark list and the caption, 1878 in the narrative, and the roll says
  **1878** — the narrative is the one agreeing with the roll. *Check the roll
  each time rather than carrying the previous document's direction forward; a
  pattern that held for one statement in a series is a hypothesis about the next
  one, not a rule.*
- **A series covers the same landmarks repeatedly, so a bad address has a
  second opinion.** The Early Settlement Era statement prints the Feusier
  Octagon House at 1607 Green Street; EAS has no such address. The department's
  own Victorian Era Styles statement prints 1067 Green Street for the same
  landmark number, and that page already carried the city's survey record for
  the house. Resolved on the landmark number and the building name. *Before
  calling a statement's address unresolvable, check the sibling statements this
  repo has already read — a transposed digit in one document is often correct in
  another, and matching on a landmark number is an identification where matching
  on a street number would be a guess.*
- **The landmark number is only an identification once the city's list
  confirms it.** The statements get the number wrong as well as the address.
  One volume calls St. Ignatius Church Landmark #172, which is St. Boniface.
  Another calls Our Lady of Guadalupe No. 244, which is a Market Street
  office block. Both numbers were published, one of them twice. An EAS-exact
  address can also land on the wrong parcel under a right number: Calvary
  Presbyterian on Alta Plaza Park, the Sentinel Building on the hotel across
  Kearny Street, the Lilienthal-Pratt House on the neighbouring lot. Of 176
  resolved findings naming one number, 19 disagreed with DataSF `97yj-54sx`'s
  parcel. Most were harmless, stale APNs, and `3tsw-4idn` names them: it
  carries `Article 10 Individual Landmark` on the finding's parcel as well.
  *Before publishing a landmark number, look it up in `97yj-54sx`
  (`?landmarkno=N`). Then check that `3tsw-4idn` carries the landmark token,
  or the building's name, on the parcel you resolved.* The full breakdown is
  in the sf-context-statements dossier.
- **An abbreviated range is not a range.** Surveys print "1843-47" and
  "1761-65" for 1843–1847 and 1761–1765, dropping the digits that don't change.
  `resolve_eas.py` read the pair literally, expanded 47→1843, and reported the
  Japantown statement's Art Deco building at 1843-47 Fillmore Street as spanning
  eighty parcels. The tool now fills a short high end in from the low end.
  *A recorded range needs its high end spelled out before it is expanded.*
- **A parcel found by point can outvote three that were stated.** EAS leaves
  some address rows without a `parcel_number`, and the resolver places those by
  the point their coordinates fall in — which DATA-SOURCES.md already warns sits
  centimetres from a boundary. Inside a recorded range that turned one lot into
  two: 1944 Fillmore Street landed on the neighbour and declined 1940–1946
  Fillmore Street, an extant National Register building whose other three
  numbers all state the same parcel. The tool now takes the stated parcel and
  says so. *Weigh what the record states above what a coordinate implies.*
- **A permit name with no role label near it walks straight onto a page.**
  `seed_pages.py names` flags role words, firm suffixes and titles, so it never
  saw DBI's intake prefix: "one-stop:peter burns:revision to pa …" carries none
  of them. Two names were seeded onto a Japantown page, and a third had been
  sitting on a Mission page since whenever it was seeded. `NAME_HINT` now catches
  the prefix and all three names are on the redaction list. *A privacy filter
  built from role words misses every name that isn't introduced by one — test it
  against the raw text of the pages you just wrote, not only against its own
  flags.*
- **When a source prints both the historical and the current address, looking
  up the historical one resolves silently onto a neighbour.** The Russian Hill
  statement heads each demolished building with its pre-renumbering number and
  adds "site of today's #N". Every one of those old numbers — 2507, 2509, 2513,
  2517, 2519 Larkin, 2612 and 2614 Polk — is still a live EAS address on the
  same block, so `resolve_eas.py` placed six 1870s cottages on the parcels of
  buildings that are standing today, with a confident method sentence each. It
  showed up only because 2509 Larkin landed on the parcel of the extant 1888
  house next door. *A renumbering trap does not always look like a miss; the
  dangerous ones look like clean matches. When a record gives today's address
  for a site, place on that and say so.*
- **EAS holds the numbered streets as zero-padded ordinals**, so a source that
  spells one out — "285 Second Street" — failed at the *street*, not the number,
  and came back "not a street in the city's address registry" for one of the
  busiest streets downtown. `resolve_eas.py` now maps spelled-out ordinals to
  EAS's form (`SECOND` → `02ND`) and states the mapping in the method. *A
  lookup that fails on the street name rather than the number is a spelling
  problem, not a finding.* **The digits fail the same way and were not
  covered**: a survey that writes "20 2nd Street", which is how nearly every
  report writes it, lost 1st, 2nd and 3rd Streets whole — 130 findings in the
  middle of downtown — until the same mapping was taught to accept `2ND` as
  well as `SECOND`.
- **A survey of a redevelopment area is a record of buildings that were about to
  come down, and some did.** The Transit Center survey lists thirteen active
  projects that would demolish buildings it had just inventoried; three of its
  parcels now carry buildings the assessor dates after the survey was written.
  A construction date published on those pages would describe a building that is
  gone. *Compare the assessor's year built with the source's on every finding,
  and where the roll year postdates the source, state both years and let the
  page's `unknowns` carry the disagreement — never assert a demolition the
  source does not record.*
- **Two surveys of the same buildings do not fit in one page.** The Transit
  Center survey area sits inside the Central SoMa survey area, which this repo
  had already published; 57 of the 123 pages the run reached already carried the
  other survey's `historic_survey` panel, and the renderer holds one. Their
  ratings could not be shown at all, and only the fact the other survey lacks —
  district-contributor status — reached those pages, as a timeline entry.
  *Before planning where a district statement's facts will go, check which of
  its parcels the repo has already documented from a neighbouring survey.*
- **A page-level fact still needs its finding marked published.** Writing a
  surveyed year into `building.completed_conflict` while declining the finding
  that supplied it left a page stating a disagreement with no entry in its
  `sources` — an unsourced sentence, which the root AGENTS.md forbids outright.
  *A finding that reached the page in any component is published, whatever
  component it reached, and the source entry goes with it.*
- **The resolver's path and its manifest disagreed about a parcel's lowest
  number**, because the path reaches EAS rows filed under a since-retired parcel
  and the manifest did not. The seeder put the page at 657 Mission Street while
  every resolution pointed at 655: one parcel, two places, and the facts landing
  on neither. `build_manifest` now carries the path's own number into the list
  it hands the seeder.
- **A parcel with no row on the assessor's secured roll cannot become a page,
  and on an architectural corpus that selects for exactly the best buildings.**
  Eight resolved Russian Hill parcels have `in_asr_secured_roll: false` and no
  roll row in any year, so `seed_pages.py` skipped them: 945 and 947 Green, 2555
  Larkin, 2500 Steiner, 2000 and 2006 Washington, 1925 Gough. They are the
  1910s–1920s apartment houses, several of them the "cooperative" buildings the
  report itself describes — the parcel is not assessed as one property. This is
  the condominium rule's cousin and it bites the same way: *the rule that keeps
  the site honest about parcels also holds back the most-documented buildings,
  so say which ones in the dossier rather than letting them vanish into a
  count.*
- **A project table without a date column is not a dated record.** The New Deal
  statement lists hundreds of WPA projects by facility, address and scope of
  work, with a project *number* where a year would go. Fifty-nine findings in
  that batch were first written with a year the document never states — 1935,
  because that is when the agency started — and every one had to be corrected to
  the agency's own span before publication. The evidence bar wants *a date, a
  street number and a citation*; a table that gives two of the three gives two of
  the three. **Before writing a year into a finding, find the sentence that says
  it.** Where only a span is defensible, record the span and say in `extra` why.
- **A privacy filter tuned to full names misses the initialled ones.**
  `NAME_HINT` learned DBI's `one-stop:` intake prefix after two names walked onto
  Japantown pages, but the redaction list only held the names in the form those
  permits printed them. This run's seeding surfaced `one-stop:p.burns` on the
  zoo's page, and a repo-wide sweep of the same prefix found `m.tjoe`, `mtjoe`,
  `m tjoe`, `susan leong`, `eric. omokaro` and `neil f.` already published across
  sixteen pages. *A name on the redaction list is one spelling of that name;
  after every bulk seed, grep the whole repo for the intake prefixes, not just
  the pages you wrote.*
- **A note that only exists in `data.json` is not on the page.** Findings runs
  have been writing conflicts into an `unknowns` key since Market & Octavia, and
  `seed_pages.py`'s renderer never read it — the disagreements reached the repo
  and stopped there. The renderer reads it now, and since issue #118 states
  them on the line closing the timeline. *When you invent a key, check that
  something renders it.*
- **The natural way to write up an inventory finding is the one thing the design
  contract forbids.** A source that says nothing about a building except that it
  is on a list invites the sentence "Picked out by a 2007 walking survey as a
  house predating…" — which is exactly the `a survey records…` pattern the root
  AGENTS.md rules out of a page body. It went onto 129 pages across two batches
  before an audit caught it, because it reads like content rather than like
  attribution. The line: a listing or designation **event** may be stated as an
  event, the way the North Beach pages state a 1982 survey listing; an ordinary
  fact about a building must be stated as a fact, with the attribution left to
  the Sources footer. *Grep the descriptions you are about to publish for
  "survey", "statement", "report" and "according to" before rendering.*
- **A generic entry published beside a specific one is a duplicate, not a second
  finding.** Sources that carry both an inventory and a narrative name the same
  building twice, and the narrative always says more — a firm year, a builder, a
  style. Publish both and the page's one timeline shows two items at the same
  date, the second saying less. Four Parkside findings were declined for this.
  *Before publishing a source with both parts, group the resolved findings by
  parcel and read every page that gets more than one.*
- **A read whose resolve step is blocked must still land on `main`.** The South
  of Market statement was read cover to cover — 118 pages, 155 cited findings —
  in a session whose network policy blocked `data.sfgov.org`, so nothing could
  be resolved. The PR was opened, published nothing, and was closed unmerged
  an hour later; the whole read sat on an abandoned branch for a week, invisible
  to `check.py --stats`, which counts open loops only among findings files that
  are *on disk*. The next run found it only by reading a closed PR's comment.
  *A blocked run's findings file is the expensive half of the work. Merge it,
  even with every entry `unresolved` — a stranded branch is indistinguishable
  from work nobody has started.* And check DataSF answers before planning a
  run; one `curl` decides whether the run can finish. Query `data.sf.gov`:
  the old `data.sfgov.org` host still redirects a bare request but answers 403
  to anything carrying `$where` or `$select`, which looks exactly like a
  blocked network.
- **The renumbering guard is a refusal, not a verdict, and the assessor usually
  settles it.** For a modern survey of old buildings the guard fires on the
  whole pre-1910 stock — 47 of the South of Market statement's findings — because
  its only exemption is a record that prints its own block and lot, and a
  narrative statement prints neither. The check it names but cannot make is
  already in the fetched roll: compare the record's date to
  `year_property_built` on the parcel the join chose. On that batch 22 agreed
  within three years, most of them exactly, and were resolved by hand; the rest
  were off by 10 to 124 years and stayed unresolved, including an 1854 mansion
  on a parcel the assessor dates to 1922 — the exact error the guard exists to
  catch. The guard now prints the comparison in its note. *When a tool refuses,
  ask what evidence would change its mind and whether you already have it.*
- **A resolution you make by hand needs `by_hand: true`, or `apply` eats it.**
  `resolve_eas.py apply` recomputes every entry that is not `rejected`, so a
  hand judgement the guard's own note invited would silently revert to
  `unresolved` on the next run — work that looks done and then isn't. `apply`
  now also preserves `resolution.by_hand`; set it whenever you overrule or
  supplement the tool.
- **`seed_pages.py names` goes quiet once the pages exist.** It only inspects
  parcels still marked seedable, so running it after `seed-list` — which is when
  the root AGENTS.md's instruction reads most naturally — reports zero
  descriptions and zero flags, which looks like a clean privacy pass and is not
  one. It also wants the EAS neighborhood name (`"Sunset/Parkside"`), not the
  directory slug. *Do the privacy pass by reading the `data.json` files the run
  just wrote, and test against the raw permit text rather than the tool's own
  flags.*

- **"Rejected, not resolved" for a demolished building cannot be automated, and
  trying it showed why.** The rule is right and the tooling gap was real, so a
  run taught `resolve_eas.py` to reject any finding whose record marks the
  building gone — then ran it over every findings file in the repo before
  trusting it. A regex over any `*_as_recorded` field would have rejected
  **fourteen correctly published findings**, because the thing that came down is
  usually not this building: the *first* St. Francis Hotel of 1904, one academic
  building of a campus, "demolished except for vertical sign", "largely destroyed
  in the Great 1906 Earthquake". Narrowing to a bare marker in
  `status_as_recorded` still rejected the **Swedenborgian Church**, which two
  volumes of the professionals biographies mark demolished and which stands,
  landmarked, at 3200 Washington Street. So the tool raises and the person
  decides: `report` now prints every demolition marking in its own section,
  split into stated-plainly and mentioned-in-passing, and `decide()` changes
  nothing. *Before wiring a rule into a tool, run it over every findings file in
  the repo and read what it would have changed — a rule that is right about the
  general case can be wrong about a source that is wrong about itself.*

- **A source can name a well-known institution and give the address of a
  different building of the same name.** A citywide biography credits Gilbert
  Stanley Underwood with "US Mint, 88 5th Street, 1935-1937". 88 Fifth Street is
  the **Old Mint of 1874** by Alfred B. Mullet — extant, landmarked, already a
  page here — and the Mint Underwood supervised in the 1930s is a different
  building elsewhere in the city. EAS matched, the parcel was live, the roll year
  agreed with nothing in particular, and no check in the pipeline objected: the
  address is real, it is simply not this building's. **When a finding names an
  institution rather than a street number alone, ask whether that institution was
  at that address on that date** — an institution that moved takes its name with
  it, and every downstream tool knows only that the number exists.
  *The institution can also have stayed put and still be on the wrong parcel:*
  St Francis of Assisi's sources print 610 Vallejo, which EAS puts on the
  parish rectory next door (0131008, built 1908), and six church findings went
  onto the rectory's page because the property class — churches, convents,
  rectories — fits both. The check was already on the page: 3tsw-4idn's
  `survey_name` said ST FRANCIS RECTORY. **Where a finding names a building,
  compare the name to `historic_status.survey_name` and the landmark list
  (97yj-54sx) on the parcel the join chose.** Sacred Heart in Hayes Valley is
  the second case, made by earlier runs of other sources: its rectory at 546
  Fillmore Street carried the church's 1898 construction, and its convent at
  660 Oak Street the Black Panther breakfast programme that ran in the church
  basement. *A run that lands on one building of a parish or campus reads every
  sibling page before it writes*, and says in `unknowns` where an existing
  entry sits next door.
- **A landmark table's street number can be wrong while its landmark number is
  right, and the wrong number can be real.** The Modern context statement's
  landmark table prints the Crown Zellerbach Building (No. 183) at 590 Market
  Street; EAS files 590 Market on the Hobart Building next door, itself a
  landmark, so a `designation` fit the parcel and it published there (#205,
  moved in #380). The same document says 1 Bush Street twice, and a finding
  from **the same batch** already sat on 1 Bush. **When a finding carries a
  landmark number, look the number up in 97yj-54sx and compare its `apn` with
  the parcel the join chose** — and run `check.py --find` on the building's
  name before resolving: two findings about one building on two parcels means
  one of them is wrong. *Measured over every findings file: 176 resolved
  findings name exactly one landmark number and 19 disagree with 97yj-54sx's
  APN — mostly an adjacent lot after reparcelization (Mills Building,
  Hallidie), but some because the source printed the wrong landmark number
  (St Ignatius as No. 172, which is St Boniface's). So the landmark list
  raises the question; it does not decide it.*

- **When a building has been moved, the fact belongs to the parcel it stands on
  now.** The Englander House was built at 807 Franklin Street in 1880 and rolled
  to 635 Fulton Street in February 2021; the source prints both addresses. The
  construction credit was published at 635 Fulton with the original address
  stated in the sentence, because publishing at 807 Franklin would hang an 1880
  house on whatever occupies that lot today. This is the Russian Hill
  "site of today's #N" rule inverted, and it has the same shape: *the parcel that
  carries the building wins over the parcel that carries the old number.*

- **A locator computed by searching a quoted span silently falls back to page 1.**
  A generator that finds each finding's page by looking its `raw.text` up in the
  extracted pages returns nothing when the quoted sentence wrapped a line break,
  and a naive `hits[0] if hits else 1` writes `p. 1` into the citation — ten of
  them in one run, on a source where page 1 is the cover. Nothing downstream
  checks a locator, and a wrong page is exactly the "citation resolves" defect
  step 5 exists to catch. *Normalize whitespace before the lookup, fall back to a
  short distinctive key such as the address rather than to a constant, and fail
  loudly when no page matches.*

- **A month-precision date printed raw on 68 pages, unnoticed.** The timeline
  formatted a full ISO date into "August 24, 1896" and left everything else
  alone, so a source that knows the month but not the day — a directory issue,
  a water-service record — wrote `1896-10` into `historical_record` and the
  page printed that string, next to a formatted date from the line above it.
  It had been doing so on 68 pages across nine neighbourhoods since the first
  run that used the form. Nothing failed: `validate.py` only asks that the HTML
  match the renderer, and it did. *A date precision the extractor can express is
  one the renderer has to be taught; write one of each precision and read the
  rendered rail before you publish a batch.* Twelve of the 68 are on
  `scripts/render-backlog.txt` and still print it raw until that sweep reaches
  them.

- **Putting a lost address on a street hub freezes that hub's list.**
  `seed_pages.py hubs` refuses to rebuild any street hub carrying a section
  beyond its generated lead-and-list template, so the "The lost corner"
  write-up on the Danvers Street hub is why that hub's four entries are now
  hand-maintained. The runbook offers the surviving building's page **or** the
  street hub for an address EAS no longer holds, and it reads as a free
  choice; it is not. Douglass Street has a hundred pages and gains more with
  every seeding run, and freezing that list to carry a demolished brewery
  would have cost far more than the story was worth — so the brewery went onto
  109 Douglass Street, the partner's house next door that survived it.
  *Count the pages under the hub before choosing the hub.*

- **A row of buildings is not a range, and the resolver cannot tell them
  apart.** `resolve_eas.py` expands a recorded range on the assumption it is
  one building with a two-number address, which is right for "1940–1946
  Fillmore Street" and wrong for "3253 through 3259 Baker Street" — a row of
  four houses on four parcels, which it then declines. The fix is at extraction
  time, not in the tool: record only the two numbers the source actually
  prints, one finding each. The buildings between them are real, but their
  numbers are an inference, and a source will tell you so if you let it — the
  PPIE statement calls 215-287 Avila Street *twelve* bungalows and 2122-2146
  Bay Street *five*, spacings that enumerating by parity would have got wrong
  both times.
- **A privacy filter built from role words also misses the bare preposition.**
  The `one-stop:` lesson above widened `NAME_HINT` to catch DBI's intake
  prefix; it still let "walk in cooler per jesus zapien" onto a Marina page,
  because "per" introduces a name with no label at all. The pattern now flags
  two lowercase words after `per` or `by`, which is noisy — "per field
  findings" flags too — and that is the right trade for a list a person
  reviews. *Every widening of this filter so far has come from a name that
  reached a page. Check the pages you just wrote, not the filter's own output.*
- **A roll build year of 1900 is a floor value, not a construction date.**
  Civic and institutional parcels come off the assessor's secured roll as built
  1900, and the PPIE statement says outright that 1900 on the roll may stand
  for something earlier. Publishing it as a source-versus-assessor
  disagreement invents a conflict that isn't there. Where the parcel holds
  several buildings of several dates, say that instead.
- **A parcel can resolve perfectly and still be unable to carry a page.**
  `sf-parcels` marks some active parcels `in_asr_secured_roll: false`, and
  those have no roll row in any year — so `seed_pages.py` has nothing to build
  a page from and skips them, silently, in a line among its output. This is not
  the condominium case and the resolver does not catch it: EAS matches, the
  parcel is active, `resolve_eas.py` says `resolved`. **After seeding, diff the
  manifest against the pages that now exist** — the gap is this. The findings
  are `resolved` with `publish: declined`, which is the "Resolved, no page"
  column of the PR table. Large multi-unit buildings are where it concentrates:
  the Large Apartment Buildings statement lost 11 parcels this way and 10 more
  to condominium APNs, 30 of 89 findings between them.
- **A multi-family theme loses a large, predictable slice to condominium
  conversion.** Small multiple-unit buildings are exactly the stock the city
  converted, so on a theme whose subject *is* multi-family housing the
  condominium rule bites hardest: 13 of 19 unresolved findings in the Flats and
  Small Apartment Buildings statement, and 49 of 161 across it and its companion
  volume once the secured-roll cases are counted too. Budget for roughly a
  quarter of such a batch never reaching a page, say so in the coverage note,
  and do not report it as a resolution failure — the addresses are right and the
  buildings are standing.
- **Check the resolver's neighborhood against the directories the site
  actually has.** `--area-from-nhood` files on the analysis neighborhood the
  assessor and EAS give the parcel, and that vocabulary is not this site's:
  "Twin Peaks" is a real analysis neighborhood and not one of the 40
  directories under `san-francisco/`. The manifest will name it anyway and the
  seeder will create it. `ls san-francisco/` before seeding.
- **Read the target page before writing the fact.** A citywide theme crosses
  every neighborhood statement this project has already mined, so a good share
  of its parcels arrive already documented. Nine of 53 pages in the Flats and
  Small Apartment Buildings run already carried research content, and it cost
  one declined finding, three rewordings and three stated disagreements to
  handle them honestly. What a citywide statement usually adds to a page a
  neighborhood statement reached first is the *type and style*, not the
  architect — the neighborhood survey nearly always had the architect already.
  Check `historic_survey.source` too: the renderer holds one survey panel per
  page, and a second statement's panel cannot go on.
- **Where a source names its own neighborhoods, they beat both filing rules.**
  Proximity and `--area-from-nhood` are both guesses about geography; a context
  statement saying "both located within Noe Valley" is not. On a scattered
  batch the two rules will disagree on a fifth of the findings and split about
  evenly on which is right, and the source's own attributions broke every tie
  correctly in the run that measured it.

- **A table that prints a build year in one column and a use in the next is
  not a dated record, and the giveaway is the assessor's roll.** The SoMa
  Filipino addendum's appendix survey prints YEAR BUILT beside an ASSET that is
  whatever the surveyor found there in 2011. On the rows before about 1960 that
  year is the assessor's own build year — it matched the 2025 roll on **twelve
  of the fifteen** rows where the roll carries one — so publishing the pair as
  one event put a child care centre at 1949, a Filipino cultural centre at 1908
  and a monument at 1900, five entries that had to be withdrawn a PR later. The
  test is cheap and it is now a tool: **compare every finding's date with the
  parcel's `year_built` before publishing**, and where they are equal and the
  fact is not the building going up, the date probably belongs to the building
  rather than to the fact. `check.py --overlap` prints these under *by the roll
  year*. A use that genuinely began the year the building opened is real — say
  so in the publish note rather than deleting the check.
- **On a theme study organised by an institution, what survives an overlap is
  the client.** The Clubs and Social Halls statement collided with the
  architect biographies on nearly every building the site already had: same
  address, same year, same architect, different sentence. What it alone
  carried was who the building was *for* — 609 Sutter Street was on the page as
  "Marines Memorial Club, designed by Bliss & Faville" and nowhere did it say
  the building went up in 1926 as the Western Women's Club. **Trim such a
  finding to the client and the original name rather than declining it**, and
  check `building` before you write: an architect the page already credits is a
  duplicate, an original client is not.
- **An address inside a parenthesis is invisible to a street-name grep when the
  street is a number.** The Clubs statement gives every building as
  *"(1620 Stockton Street, built in 1935, designed by John A. Porporato)"*, and
  a pattern keyed on a capitalised street name silently drops 2700 45th Avenue,
  3543 18th Street and 2850 19th Avenue. This is the same failure as the Early
  Residential study's ALL-CAPS captions, from the opposite direction. *Grep is
  for finding the seam, not for the extraction; a fifty-page statement gets
  read.*

- **A hyphenated `street_number` is a range the resolver cannot read.** It looks
  the number up literally, finds nothing, and reports "EAS has no address near it
  on this street" — which reads like a dead address and is really a mis-filled
  field. The range goes in `extra.address_range_as_recorded`; `street_number`
  holds the low number alone. The biographies A–C batch lost **40 resolutions**
  to this before anyone read a decline closely enough to notice that 809-811
  Pierce Street is an address EAS holds on one parcel. `check.py` now fails an
  unresolved finding with a hyphen in `street_number` and no recorded range.

- **The assessor's roll year is the cheapest test of whether a source's
  addresses are today's addresses.** Take every published finding older than
  1910, compare the source's year to `year_property_built`, and look at the
  distribution. A source printing modern addresses of surviving buildings
  clusters: the biographies A–C volume put 30 of 89 exactly on the roll year, 53
  within three years, 78 within ten. A source printing pre-1909 numbers would
  scatter instead. **Run it before trusting a secondary source's addresses, and
  run it in reverse afterwards** — findings whose roll year falls *long after*
  the source's date are the ones on a parcel that has since been rebuilt, where
  "Designed by X" is a claim about a building that is no longer there. State
  that disagreement in `unknowns`; never adjudicate it, and never let it become
  a silent assertion about the standing building.

- **A publishing script is not idempotent unless you make it so.** A second run
  reads back its own first run's prose, decides the page already carries the
  fact, and declines findings it published an hour earlier — leaving pages with
  facts and a findings file that says they were declined, which is the exact
  "done but unrecorded" state this module pays most to avoid. Two rules make it
  safe: compute "does the page already say this?" from entries whose `source` is
  **not** this run's, and decide `published` from whether the page *carries* the
  fact after the edit, not from whether this invocation wrote it. If in doubt,
  strip every entry carrying your source id from the pages and re-apply from
  scratch — that is cheap and it is the only way to get a clean count.

- **A source cited in a page's footer with nothing on the page from it is a
  bug.** Declining a finding after the sources entry is written leaves the
  citation stranded. Sweep for it before committing: every page carrying your
  source id must have a published finding, and every published finding's page
  must carry the source id.

- **An undated fact has two homes on a page, not one.** A credit goes in a spec
  row (`building.architect`, `.builder`, `.developer`, `.name`); a survey's own
  observation — style, physical integrity, a listing, a character-defining
  feature — goes in the `historic_survey` block, which carries no year by
  design. Neither is the timeline, which orders by date and renders a dateless
  entry as a row reading *unknown*. Say in `publish.note` which of the two took
  it; `check.py` looks for the words *spec row* or *survey block*.

- **Before writing "nothing on the page could carry it", read the whole
  `data.json`.** Five findings were marked published with a note saying the page
  had nowhere to put them, when `building.architect` and `building.name` were
  holding them the whole time. The audit that wrote those notes looked at
  `historical_record` and `building` and never at `historic_survey`, where 25 of
  the same sweep's 40 findings turned out to live. A page component you forget
  to look at reads exactly like a page component that doesn't exist.

- **A source that prints its own parcel has handed over a test, not just a
  tiebreak.** `resolve_eas.py` used the recorded assessor block and lot to
  *choose* among the parcels a range spans, and never to *check* a resolution it
  had already made — so on a 724-page scan the only guard against an OCR digit
  was the street number, which is itself OCR. Running the comparison over the
  whole batch by hand found the shape immediately: 147 of 167 exact, 15
  re-lottings since 1990, and 5 on another block, of which two were a 3/5
  confusion in the scan (849–853 Valencia printed as block 5996 for 3596) and
  three the record's own error. *`report` now prints that comparison, splitting
  re-lottings from block disagreements; put the printed block and lot on every
  finding from a scanned source, and read every block disagreement before
  applying.*
- **A survey's own column may not be the survey's own claim.** The UMB
  survey's appendix table heads its YEAR column "the year of construction
  according to the Assessor's Records. It is not necessarily accurate."
  Published as a construction date it restates the roll; published as a
  `completed_conflict` it asserts a disagreement between the assessor and the
  assessor. The same document's inventory forms date the building from city
  directories and the trade press, and *those* are evidence. *Read the key
  before treating a column as something the source is claiming.*
- **A survey selected on a hazard is a survey of buildings that were about to
  be replaced.** The Transit Center lesson said to compare the roll year with
  the source's on every finding; the unreinforced-masonry survey says how to
  read the answer. A roll year a few years off is a dating disagreement and
  belongs in `unknowns`. A roll year *decades* later — 1913 against 2022, 1907
  against 2001 — is not a disagreement at all: the building the source
  described is gone, and publishing its architect and date would describe
  something that does not exist. Seven of that survey's parcels were declined
  on that rule. *Set a threshold, decline above it, and say so in the publish
  note.*

- **An Excel-printed PDF table has no rows in its text layer.** The Showplace
  Square survey data is an `.xlsx` printed to PDF: cells wrap, and a row's
  parcel number, address and note sit on three different baselines, sometimes
  above one another's rows. `pdftotext -layout` and every y-clustering parse
  built on it mixed adjacent buildings' architects, styles and dates. The row
  boundaries are in the **content stream**, where each row starts with a `Td`
  that returns the pen to the first column's x; splitting there and taking each
  drawn string's column from its x rebuilt all 633 rows, and disagreed with the
  layout parse on 167 fields — correctly, every time. *Where a table's rows
  matter, read the content stream, not the rendered text; and parse it twice by
  different means and diff the two before trusting either.*
- **Two readers of the same field will eventually disagree, and the failure is
  silent.** `resolve_eas.py` parsed `address_range_as_recorded` in two places —
  once to decide which parcels to fetch, once to decide a finding — with two
  copies of the regex. A batch that wrote its ranges in a shape only one copy
  accepted had every ranged building's parcel left unfetched, and then declined
  those findings for "not an active parcel in sf-parcels", which is a sentence
  about the city rather than about the tool. 57 findings. *One reader per
  field; and when a lookup fails, check that what it looked up was ever
  fetched.*
- **In a storefront corpus, the date belongs to whatever the caption describes.** "A
  ceramic veneer storefront at 2215 Irving Street, constructed in 1936" dates the
  storefront; the roll dates the building to 1924. Recorded as a construction fact it
  becomes a `completed_conflict` asserting a disagreement that does not exist, and the
  resolver cannot catch it because the address is perfectly good. Two findings were
  corrected after the publication review for this. *Before writing a year into
  `building.completed` or `unknowns`, ask what the sentence is dating.*
- **`--area-from-nhood` is a per-finding judgement, not a per-batch switch.**
  On a citywide theme the batch lands on six streets in six parts of the city,
  and the two rules disagree in both directions. The switch was right for
  Valley Street (Noe Valley, not the Glen Park of the nearest published page)
  and Peralta Avenue (Bernal Heights, not the Mission) — and wrong for 1227
  24th Avenue, where the site files the 1200 block under `inner-sunset` while
  the analysis neighborhood is Sunset/Parkside, so it would have separated the
  page from 1234 next door. *Run `report` both ways on a scattered batch, and
  where the site has already settled a block, follow the block.*
- **One existing page is not a settled block — and it may itself be misfiled.**
  Proximity files a new page under the area of the *nearest published page*, so
  where a street has exactly one, that page decides the whole corridor. Both
  singletons a citywide theme study landed next to were wrong: 202 Clipper
  Street sits under `castro` where the assessor says Noe Valley, and 279 Ney
  Street under `bernal-heights` where the assessor says Excelsior, and
  proximity would have copied each error onto three new pages. *Before letting
  proximity win, check the neighbour's own `analysis_neighborhood`.* The
  90-page corridor on 21st Street beat the assessor's slug on the same run;
  the single page did not.
- **A cultural statement's densest seam is a transcribed city directory, not a
  table.** The SoMa Filipino heritage addendum has an inventory table of 22
  addressed rows and a narrative that yields 98 more, because the narrative
  reads directories year by year and so prints a named organisation or business
  at a numbered address on a dated line over and over — sixteen Manilatown
  storefronts in one paragraph. *Before judging a statement with no appendix,
  grep the prose for a run of numbers on one street.*
- **On a statement about a demolished community, a low resolution rate is the
  subject showing through.** 26 of 33 unresolved findings there were addresses
  EAS no longer has, because Manilatown was razed for the Financial District
  and Japantown for redevelopment — which is what the document is about. Report
  it as coverage, never as a failure, and never reach for a nearby surviving
  number to rescue one.
- **A method sentence written for one corpus lies about every other one.**
  `resolve_eas.py`'s no-street-number branch said "No street number in the
  catalogue title or the archivist's address note" — true of `digitalsf`, false
  of a survey PDF, a newspaper or a book, and it went into the audit trail of
  two findings from a Planning theme document. The tool serves every source;
  its sentences have to as well.
- **A privacy filter built from digits misses the letter.**
  `seed_pages.py`'s `generalize_units` rewrites "unit #4" to "one unit" and
  leaves "unit a:" alone, because `_UNIT_NUM` requires a digit. 315 permit
  descriptions across the site carry a lettered designator, one of them on a
  page seeded by this run. Same shape as the `NAME_HINT` lessons above and the
  same moral: *every widening of a privacy filter here has come from something
  that already reached a page — so check the pages you just wrote.*
- **A filter built from suffixes takes the sentences too.** The survey's note
  column names the firm for most buildings and describes the architecture for
  the rest, and a name-detector keyed on "Co.", "&" and capitalisation read
  "Intact small-scale industrial building with finely executed brick cornice"
  as an occupant and put it on a page. The leading word is the tell: an
  adjective at the head of a note means the surveyor is describing, not naming.
- **A privacy filter built from role words misses the role it doesn't know.**
  `NAME_HINT` knew owner, applicant, architect, engineer, contractor, tenant,
  landlord and four honorifics, and did not know **inspector** — the one label
  DBI uses that no other pattern fires on, since "per inspector adwin lau" has
  no firm suffix, no "one-stop" prefix and no bare preposition. Two dozen named
  building inspectors were sitting on published pages when this run happened to
  grep for them. *A role-word list is a list of the roles somebody thought of;
  grep the corpus for the shape, not for the words you already have.*
- **And it misses the punctuation, not just the designator.**
  `generalize_units` handles "unit #4" and now "unit a", but died on
  **"unit #:233"** — a colon between the "#" and the number. Widening it is
  safe only there: a bare "unit:" would read the list marker in "one unit: 1.
  rehabilitate ..." as a designator. Third lesson in this family, same moral as
  the two above.
- **When a source prints two street numbers for one building, ask EAS before
  calling it a contradiction — and never let the resolver pick.** The
  Progressive Era statement does it three times. For the Palace of Fine Arts,
  3301 Lyon in the text and 3601 Lyon in the caption, EAS carries *both* numbers
  on the one parcel: there is nothing to state and nothing to adjudicate. For
  the Roos House, 3500 Jackson in the text and 2500 Jackson in the caption, EAS
  carries both as separate parcels, and `resolve_eas.py` silently took the one
  the finding happened to carry — the caption's — whose roll year is **1937**,
  decades after the 1909 building described. The unreinforced-masonry lesson
  below is what settles it: a roll year decades later means the building
  described is not on that parcel. Publishing without that check would have put
  a Maybeck attribution and a landmark number on the wrong building.
- **A hand-corrected resolution used to fall out of the manifest without a
  word.** `resolve_eas.py manifest` decided whether a page already existed by
  testing `resolution.note.startswith("No page at this path yet")` — a string
  the tool writes itself. Any resolution a publisher corrected by hand carried a
  different note, so it was skipped, no page was seeded, and the publish step
  then declined the finding for having no page. It happened twice in one run
  (the Roos House and 4676-4680 18th Street). **Fixed:** the manifest now asks
  the filesystem whether `data.json` exists at the path. *A tool that reads its
  own prose back is testing what it said, not what is true.*
- **Two findings for one page will silently lose one, if the page carries one
  panel per survey.** A publisher that appends a `historic_survey` entry only
  when no entry from that source id exists — the right rule, since two panels
  from one survey misattribute — drops the second finding's content while still
  marking it published. It happened here at 215 and 245 Market Street, two named
  buildings on one assessor parcel. *Before marking a batch published, compare
  the finding count with the page count; where they differ, open the page and
  check the collision reached it.*
- **An illustrated style guide dates its landmarks and copies the roll for
  everything else — and says so nowhere.** The Victorian Era Styles statement
  gives a specific, researched year for every building that is a designated
  landmark (1876, 1883, 1886, 1889, 1892, 1895, 1897, 1902, 1904, 1907) and the
  bare year **1900** for nine of the eleven that are not — including a row of
  *flat-front Italianate* dwellings, a style the same document says ended
  around 1885. No key, no footnote, no column heading admits it: unlike the UMB
  survey's YEAR column, nothing in the document tells you. The tell is the
  repetition — one year, exactly 1900, on every undesignated example — and the
  confirmation is one lookup: 725 Castro Street's roll `year_built` is 1900 too.
  *In a document with no inventory table, check the source's years against the
  roll before publishing any of them; where they are the roll's, publish the
  style and drop the date rather than restating the assessor to himself.*
- **A renderer that stops crashing has not started reproducing.** Fixing the
  `TypeError` that killed the "Street numbers" row on a hand-authored page did
  not make the renderer produce that page — it made it produce a *worse* one,
  quietly, dropping the hand-written description and printing an
  `address_range` dict raw into the breadcrumb. `scripts/render-backlog.txt` is
  what stands between that page and a bulk sweep. *After fixing a render crash,
  read the diff before you trust the page: a loud failure is safer than a silent
  rewrite, and the page may need `"rendered": false` rather than a fix.*
  (Resolved by the #147 sweep: the breadcrumb goes through `range_label` now,
  and the backlog is empty and gone. The lesson holds; the example no longer
  reproduces.)
- **A multi-column key list reads correctly in `pdftotext`'s raw order and
  wrongly under `-layout`.** The Russian American statement's two appendix maps
  are keyed to three-column lists of numbered entries. `-layout` reconstructs
  the page line by line, so a wrapped entry in the first column runs straight
  into the second column's next line and two businesses merge into one; raw
  reading order emits each column as a contiguous block and is exact. That is
  the opposite of the advice for scanned tables above, and the two together are
  the real rule: *a PDF has three readings — `-layout`, raw order and the
  content stream — and which one is right is a property of the document, not of
  the project. Try all three on one page and diff them before reading the rest.*
- **An undated row in a dated table takes the table's date, not yours.** Sixty
  of the Russian American statement's appendix entries print a decade; the other
  sixty-nine print nothing, and the only date the document gives them is its own
  table heading — "1920s-1940s" for the interwar Fillmore, "ca 1940s-present"
  for the post-war Richmond. Every one of those sixty-nine was first written
  with a decade the run had supplied itself, which looks exactly like evidence
  and is not. This is the New Deal lesson's second half: that one said *find the
  sentence that says the year*; this one says *when there is no sentence, the
  table's own heading is the span, and `extra.date_basis` has to say so.*
- **A source that says an area was demolished has told you how its addresses
  will resolve.** The Russian American statement says twice that every building
  in the interwar "Russian center" came down in the Western Addition
  redevelopment — and 137 of its 164 unresolved findings came back "no EAS
  record", almost all in those blocks. The blanket statement is not colour, it
  is a prediction, and the useful consequence is the opposite of the obvious
  one: *the findings to look at hardest are the ones that resolve anyway*,
  because the city reissued those numbers on the buildings that replaced them.
  Comparing the roll's year built with the latest date the source gives caught
  22, one of them a 1920s shop landing on a 1974 superblock that carries 69
  numbers of that street on a single parcel.
- **`seed_pages.py render` does not respect `scripts/render-backlog.txt`.** The
  backlog grandfathers pages whose HTML the renderer cannot yet reproduce, and
  a bulk `render` over a batch's page list will quietly sweep any that happen to
  be in it — 2727 Pierce Street lost its "Casebolt House" tag, its hand-written
  meta description and a note about omitted permits, and `validate.py` then
  reported the page as ready to drop from the backlog. The renderer has no
  `data.json` key for any of the three, so the fix is to keep the hand-written
  file. *Before rendering a batch, intersect its page list with the backlog, and
  read `git diff` on every page in both.*
  (Resolved: `cmd_render` reads the backlog, and the #147 sweep then emptied it
  — 2727 Pierce keeps its Casebolt House tag and its omitted-permits note under
  the renderer. The general rule survives the backlog that prompted it: read
  `git diff` on a bulk render before trusting it.)
- **A privacy filter's tidy-up only handles the name at the end of a clause.**
  `redact()` dropped a dangling connective before punctuation, so "correct acc
  violation-repair by mr. mcabe instructions" became "…repair by instructions"
  and "notice by john sims on 12-12-2001" became "notice by on 12-12-2001" —
  the name gone, the sentence broken, and both shipped to a page. It now also
  drops a connective left pointing at a second connective. The neighbouring
  half of the fix is the redaction file's own `_order` rule: list "harold lewis
  and assc" before "harold lewis", or the firm's remnant is stranded the same
  way.

- **A document's own recommendation is a fact about the building, not about the
  document.** "The statement recommends the property for landmark designation"
  names the source in the page body, which the publishing rules forbid, and 47
  descriptions in one batch were written that way before anyone noticed —
  because when the source's judgement *is* the finding, attributing it feels
  like accuracy. It isn't: state it impersonally ("Identified in 2024 as
  eligible for local landmark, California Register or National Register
  designation") and let the Sources footer say who. The one place a source may
  be named is `unknowns`, where a disagreement cannot be stated without saying
  who disagrees — and there it needs its full name, not "the statement".

- **The assessor's `year_built` of 1900 is a bucket, not a date, and a reverse
  date check that forgets this calls extant buildings demolished.** Volume A–C
  established a cheap and valuable check: a finding whose roll year falls *more
  than fifteen years after* the source's date is usually about a building that
  no longer stands, and thirteen pages carry that caution. Run mechanically over
  volume G–I it fired twenty times and was wrong seventeen of them — every
  Charles Hinkel house of 1883 on Broderick and Pine, and the Havens Mansion of
  1884, a designated city landmark, all of which the roll dates 1900. **1900 is
  21% of every roll year on this site** (3,090 of 14,505 pages) and 60% of all
  pre-1907 ones; 1910 is another 3%. They are where the assessor files
  "nineteenth century" and "before the fire". So: apply the check only where the
  roll year is a *specific* later year — 1986 for the 1907 Italian American Bank
  site, 2019 for the demolished Jack Tar Hotel, both of which it caught
  correctly — and treat a roll year of 1900 or 1910 as an ordinary
  construction-date disagreement instead.
- **The same check governs whether the credit may become a spec row.** Where the
  building really is a later one, writing the source's architect into
  `building.architect` misattributes the building standing there now: Hertzka &
  Knowles went onto 1101 Van Ness, whose building dates from 2019, and Lawrence
  Halprin onto 10–50 United Nations Plaza, a 1936 federal building whose plaza
  he laid out and whose architect the page already named. **Set the spec row only
  when the fact is about the building the parcel now carries**; otherwise keep
  the timeline entry, give it the kind `site history`, and leave the spec row
  alone.
- **A specific later roll year is still not proof, so the building's own name is
  the second half of the test.** Volume J–L refined the rule above: a major
  alteration re-dates a parcel, so 225 Bush Street — the Standard Oil Building of
  1922, extant and well known — carries a roll year of 1948 and tripped the
  demolition caution anyway. **State the caution only where the record gives a
  bare address**; where the source names the building (a hotel, a theatre, a
  named office block), the name is evidence that the building described is the
  one standing, and an ordinary construction-date disagreement is the honest
  form. Two of that volume's four candidates moved that way.
- **Size a batch on what its addressed half is *about*, not on how many rows
  it has.** DigitalSF's dossier ordered its 44 collections by addressed-record
  count and named the largest untouched one as the next batch. Its 184
  addressed captions turned out to be a neighbourhood newspaper's photographs of
  the people of the Tenderloin — **177 of 184 carry a personal-name shape, 82
  name someone in a role**, most of them tenants in rent strikes and evictions,
  and most of them alive. The name filter keeps all of that off a page, but
  `raw.text` carries the caption verbatim into a committed findings file, which
  is naming an occupant in the repository — the thing the privacy limits bar *at
  extraction time*. **A collection can be the largest, the best documented and
  the wrong one to read.** Check what the addressed captions say before
  budgeting a session on the count, and where the answer is people, that is a
  decision for a person and not a batch.

- **A caption's own district heading reads as a building name.** Every Worden
  plate ends "in Ingleside Terraces", `terrace` is a building noun, and the
  named-buildings filter kept the *district* as the building's name on sixty
  pages. The fix was not a stop-list: the record already carries its
  `650$a Districts--Ingleside Terraces` heading, exactly as it carries the
  `Streets--` headings the filter was already given to recognise a bare street
  name. *When a filter needs to know that a phrase is a place, ask the record
  before writing the phrase down — a catalogue that indexes by place has already
  told you.*

- **A tool that builds a page's identity from the finding rather than from the
  resolution breaks on every readdressed building.** `resolve_eas.py manifest`
  took `street_name` and `street_type` from the finding — the address as
  recorded — while taking the slug from `resolution.path`. For the Worden plate
  headed "299 Moncada Way" whose note says the address is now 101 Paloma Avenue,
  that produced a manifest entry reading `street_slug: paloma-avenue` with
  `street_name: MONCADA`, which matches no EAS row on the parcel, so the entry
  got no coordinates and `seed_pages.py` died on a bare `KeyError: 'lat'`. The
  resolution's `eas_address` is the address that was actually placed. *Anything
  downstream of a resolution should read the resolution, not the finding it came
  from — they agree on every ordinary record and disagree on exactly the ones
  the module has a rule about.*

- **A duplicate check that recognises your own writes by their wording will not
  recognise them.** `check.py --overlap` excluded a page entry when its text
  matched a finding's `description` — but a publisher trims the address and the
  date out of that sentence before it goes on the page, so "Willard E. Worden
  photographed the property at 710 Victoria Street in 1912" is stored as
  "…photographed the house." and **all sixty** of a batch's own entries came
  back as duplicates of themselves, burying the four real flags underneath. The
  reliable key is the source id: where a source cites per item, the page's id is
  the register id with the item appended (`digitalsf-8325`), so the prefix test
  works. *Same shape as the idempotency lesson above, in the checking tool
  rather than the publishing one — anything that asks "did the page already say
  this?" has to be able to tell your own writes apart, and text is not how.*

- **A pattern keyed on capitalization is a claim about the source's house
  style, and sources do not keep to one.** The DigitalSF extractor matched a
  street name as capitalized tokens, so "743 Washington street" — which is how
  that catalogue writes an address about a third of the time — parsed as *743
  Washington*. It cost three different things at once, which is why it went
  unnoticed through a whole published batch: the finding recorded
  `street_type_not_stated` about a record that stated it, the orphaned "street"
  left in the caption failed the name filter's all-capitalized test and took the
  building's name down with it, and the resolution method said "the record
  states no street type" — which sent a 12th Street address to the
  Street-or-Avenue tie-break for want of a word the record had printed.
  *Before trusting a case-sensitive pattern, grep the corpus for the lower-case
  form of what it is looking for and count.*

- **A filter that drops on positive evidence still has to be told what the
  evidence looks like from both ends.** The same extractor's
  `named-buildings-only` policy — every word capitalized, one of them a building
  noun — is the right trade for a caption collection, because a false keep is a
  privacy failure. What it lost was names the caption *frames*: "Main entrance
  to the Marines' Memorial Club", "Courtyard at the San Francisco Art
  Institute", "Bank of Canton located at …". Widening the prefix list at the
  front, stripping the trailing participle at the back, and completing eight
  noun families recovered 42 names on 53 findings with nothing lost — because
  none of those edits touched the policy, only what reaches it. **The one
  proposed widening that was rejected is the shape to remember:** "home" would
  have kept fourteen funeral homes and also "Home of Charles Berta" and "Home of
  Katherine Modesti". *A head noun that reads as a building in a firm's name and
  as a dwelling in a resident's is not safe as a bare noun, whatever the ratio —
  and the ratio is what makes it tempting.*

- **A word boundary is not a decade boundary, and the field you avoided is
  still the one you fall back to.** The DigitalSF extractor was written to read
  `260$c` precisely because `269$a` collapses a range to its first year — and
  it then failed on `\b(19\d\d)\b` against "1920s", where the trailing "s" is a
  word character and kills the boundary. Every decade date therefore fell
  through to the `269$a` fallback and was written as `date_precision: year`.
  The worst case is the one with no digits at all: `260$c` "19--" means "some
  time in the twentieth century" and `269$a` answers **1900**, which is also
  the assessor's bucket for "nineteenth century" — so the fabricated year is
  the single year this project is least equipped to recognise as fabricated.
  731 records read "19--"; over 2,100 carried a decade; **24 had reached
  published pages** before anyone looked. *A fallback is only as safe as the
  test that decides not to use it — write one input of every shape the source
  actually prints through the parser and read the output, rather than trusting
  the branch you were careful about.*

- **A creator credit does not make a name in a caption something other than a
  person in the frame.** DigitalSF's redactor read `600$a`, which is where a
  catalogue is supposed to put the people a photograph is *about*. SFP 84
  leaves `600` empty and files "Winchell, Ezra & Winchell, Led F." under
  `700$a` with `$e Photographer` — the family photographed their own house in
  the weeks after the 1906 fire — so seven captions naming a household at 747
  Baker Street went into a committed findings file untouched. The module's rule
  that a photographer may be credited is about *crediting the maker*; it says
  nothing about a caption that puts a name at a street number, which is the
  resident information the privacy limits bar outright. *Read every field the
  record files a person in, not the field the standard says it should use* —
  14,535 of that corpus's 22,360 `700` fields carry no role at all. The guard
  that stops the widening eating the evidence is worth copying: **a bare
  surname is left alone when the next word says it is a place**, which keeps
  "Canterbury Hotel" against a `700$a` of "Canterbury, Alan J." and keeps a
  street named for someone.

- **Measure a rule over the whole repo before wiring it in — and be willing to
  leave it out.** A point-placed resolution put 1458 Kirkwood Avenue on a
  parcel that states its own range as 1470–1498 Kirkwood: the address has no
  parcel number in EAS, and EAS points sit centimetres from a boundary, so the
  point landed in the neighbour. The obvious fix is to refuse any point
  placement whose parcel's stated range excludes the number. Run over every
  findings file in the repo that rule fires on **61 of 582** point-placed
  resolutions and **most of them are correct**, because `sf-parcels`'
  `from_address_num`/`to_address_num` is routinely narrower than the EAS
  numbers the parcel actually holds — "2861 24th Street" on a parcel stated
  2863–2869, "243-245 8th Avenue" on one stated 245–245. So the tool raises and
  prints how far outside the number falls, and a person decides: a parcel
  stating a single number is an incomplete field, one stating a wide span that
  excludes the number is usually next door. *Same shape as the demolition rule
  above, reached the same way — by running it before trusting it.*

- **A batch that can yield nothing is still worth defining precisely, and the
  definition is usually not the one the symptom suggests.** DigitalSF's batch
  unit is the citation string in `524$a`, so 1,678 records carrying none were
  invisible to every run — filed as one open question about "the records with
  no citation field". They are not a collection: `982$a` splits all 1,678 into
  six digital series, five of which are not photograph catalogues at all
  (newspaper *issues*, Sanborn atlas plates, five Book Arts items), and the
  whole set states no address in any field. All 37 of the candidates that made
  it an issue are false positives — 23 of them the atlas's own publisher
  imprint, "115 Broadway, New York". *When a group is defined by a missing
  field, find the field that is present before planning the read; the answer to
  "what are these?" is usually a different question's answer.*

- **A duplicate check that recognises "our own writes" by the source-id prefix
  cannot see the source's own earlier batches.** `check.py --overlap` excluded
  every page entry whose source started with the register id, which is right for
  the batch's own per-item citations (`digitalsf-8325`) and wrong for every
  other batch of a source that cites per document. 216 Pine Street and the
  Charleston Building were already on their pages, cited as
  `sf-environmental-review-333californiaoff5198sanf` and
  `sf-environmental-review-222kearnystreetd1119sanf`, and both came back clean
  against a batch that had just re-extracted them. The fix is to enumerate the
  item ids **this file** cites rather than matching the prefix; the shape to
  remember is that *the second batch of a source is the likeliest place to
  duplicate it*, and the check built to stop duplicates was blind to exactly
  that case. Neither wording nor name-and-date caught them either, so this is
  still a decision a person makes by reading the page.

- **Several parcels can be one building, and the assessor says so.** A tower
  built on an assembled block keeps its lots: the 505 Montgomery tower stands on
  seven parcels of block 227 and 100 First Street on six of block 3721. Every
  one is active, every one still carries a demolished predecessor's street
  number in EAS, and the resolver places and the manifest seeds each of them —
  eleven pages for two buildings. The roll is what distinguishes them: an
  assemblage lot comes off it with **no build year, no storeys, and a
  `property_location` naming a different street number**, and the two lots on
  block 227 that carry their own year (1907 and 1923) are exactly the two
  buildings the project kept. **Before seeding from a manifest, group its
  parcels by the roll's `property_location` and collapse the ones that share
  it.**

- **The block and lot a record prints belong to what the record is about, and
  attaching them more widely poisons the only check that tests a finished
  resolution.** The dossier's own instruction — put the printed parcel on every
  finding — was read as "on every finding *from* that document", so a project's
  block went onto the twenty buildings it merely rates around the block.
  `report` then printed two "another block" lines and three re-lottings that
  were artefacts, which is worse than printing nothing: the scan exists so that
  a real OCR digit stands out, and noise is how a real one gets missed.

- **Seeding a page restages every neighbour's "nearby" list, and nothing
  re-renders them.** `seed_pages.py seed-list` writes the new pages and rebuilds
  the street hubs, and stops there — but the renderer puts a *Same block* list
  into every page near the new one, and those pages' `index.html` files are now
  stale. Twelve new pages in one run left **67 pages the run never touched**
  failing `validate.py`, with a diff of exactly one line each. It reads like a
  disaster and is a one-command fix, but only if you know it is coming: the
  instinct on seeing sixty-seven unexplained failures is to look for what the run
  broke. *After any bulk seed, run `validate.py`, feed the paths it names back to
  `seed_pages.py render`, and read one diff to confirm the change is only the
  neighbour list.*

- **From about 2000 a planning document stops doing the research and starts
  appending it.** The environmental reviews of the 1970s and 1980s describe
  buildings in their own chapters; the ones after about 2000 bind in the
  consultant's report whole — a Page & Turnbull historic resource evaluation, a
  McGrew Architecture report, a Carey & Co. Section 106 review — and summarise it
  in two paragraphs at the front. **The appendix is the document.** Carey & Co.'s
  survey in the back of the 275 10th Street EIR dates twenty-nine properties from
  the permits on microfilm, one construction year, architect or builder and
  occupancy history each; the EIR's own chapters repeat about a fifth of it, and
  contradict it twice — naming a different owner and a different architect, and
  swapping two of three buildings' dates in the initial study. *Read to the end of
  the appendices, and where the front and the back disagree, the back is the one
  that read the permit.*

- **A street number the city has retired is usually still on the map under the
  parcel that swallowed it.** Half of one batch's unresolved findings were
  numbers EAS no longer holds, and for a project's own site buildings almost all
  of them came back with one query: the report names the lots, the lots were
  merged for the project, and the merged parcel kept one of the old numbers. 246
  and 250 Front Street are 248 Front Street; 64 and 72 Dore Street are 275 10th
  Street; 70 Oak Street is 50 Oak Street; 562–572 and 554–560 Mission Street are
  both 560 Mission Street. The resolver cannot see this, because it looks the
  number up and finds nothing. *Before accepting "the address does not exist
  today" on a finding about a project's own site, look up the other numbers the
  same record names and see whether they land on one parcel.* The vicinity
  buildings a report merely mentions are the ones that genuinely die.

- **A second architect on a building the page already credits is an addition,
  not a duplicate — and neither overlap scan will tell you so.** The name-and-date
  scan compares the *same* name, so a different collaborator never matches; the
  wording scan scores these low because the sentences share only the building.
  Temple Emanu-El's page credited John Bakewell Jr. and the professionals
  biographies credit G. Albert Lansburgh for the same 1926 building; both are
  right, because he was the associate. Publish alongside and let neither credit
  adjudicate the other.

- **A collection's subject is a claim about the whole of it; its *addressed*
  half can be a different collection entirely — so measure that half before
  writing one off.** SFP 179 sat unread for weeks because a dossier called it
  "the same collection shape" as a neighbouring collection of named tenants,
  on subject matter alone. Read, its 51 addressed records are shopfronts —
  "Daldas Grocery at 200 Eddy Street", "Angkor Laundromat at 353 Eddy Street" —
  and where a person is in the frame the caption does not name them: "Barista
  behind the counter of Cafecito at 406 Ellis Street". Exactly one caption in
  528 names anybody at a number. *The privacy limit bars **naming** a person,
  not photographing one, and "photographs of people" is not a finding until
  someone has read the records that carry an address.*

- **A recurring event, product or programme name that opens with a number will
  read as a street address on every record that mentions it, and one of them
  can be most of a collection.** "4 Corner Friday", a weekly street event at a
  Tenderloin crossing, was **100 of SFP 179's 151 apparent addresses** — two
  thirds of the collection's entire reported yield, and enough to make it look
  three times the size it is. It appeared in three spellings, so an exact-match
  refusal list could not hold it. *When a collection's address count looks
  surprisingly high for its size, group the parsed street names before
  extracting: a name repeated dozens of times is a phrase, not a street.*

- **An organisation named after a street number is rarely at that number, and
  refusing the name is only half the fix.** "826 Valencia Writing Center at 180
  Golden Gate Avenue" is one caption naming two numbers, and the extractor
  takes the first one it can parse. Refusing "VALENCIA WRITING CENTER" stops
  the wrong address reaching a page — but the parser gives up on a refused name
  rather than trying the next match, so the *right* address does not appear
  either, and the record silently leaves the batch. A fall-through was written
  and **measured before wiring: 29 records change corpus-wide and 27 are
  regressions**, because cutting the title at the match loses the caption's own
  leading qualifier and "Rear of 80 Clara Street" becomes "80 Clara Street".
  *Check what a new refusal does to the records it fires on, not only to the
  ones it saves — and enter the one address by hand rather than rewriting
  shared control flow at the end of a run.* Compare "4 Mile House Restaurant".

- **A point-in-polygon placement that skips a parcel is a conflict, not a
  result.** EAS files no parcel number on some addresses, and the resolver
  falls back to the parcel the coordinates land in. That is right when the
  parcel is the immediate neighbour with an incomplete range field — 289 Eddy
  against a parcel stating 291-299 — and wrong when another parcel holds a
  number *in between*: 353 Eddy was placed in a parcel whose own range is
  365-365, with 0338021 (355 Eddy) sitting between the two. *Read the block's
  number line before accepting a by-point placement, and where the point and
  the line disagree, leave the finding unresolved with both recorded. The tool
  prints the count of these; it cannot make the judgement.*


- **A commercial condominium refuses exactly as a residential one does, and the
  tell is a parcel with no roll row.** The directory contract defers
  condominiums because each unit has its own parcel and none of them is the
  building — and that is as true of a shopping centre split into retail, office,
  cinema and department-store parcels as of a block of flats. On the Emporium
  block, EAS files 835 and 845 Market Street under 3705049, which has no 2025
  roll row at all; the building sits under 3705050, 3705051, 3705052, 3705055
  and 3705056, each a "Shopping Center" or "Commercial Department Stores" parcel
  of the same address. *A parcel with no roll row is a master, not a mistake:
  look for its splits before deciding the address is simply gone.* This cost the
  richest single document of a batch — thirteen buildings with dates, architects
  and builders, none of which could reach a page.

- **Seeding a page rewrites its neighbours, so `validate.py` fails on pages the
  run never touched.** Every address page lists the pages near it, so a new page
  changes the rendered HTML of every page within its radius. A run that renders
  only what it edited then fails the build with a list of unfamiliar addresses
  that looks like corruption and is not. *Render every page `validate.py` names,
  not only the ones you edited:* pipe its output through
  `grep -o "render san-francisco/[^ ]*"` and re-render the lot. In one batch 25
  new pages made 60 pages need rendering, 35 of them nobody had opened.

- **Two findings on one parcel carrying the same sentence make one page item,
  and nothing checks it.** `check.py` catches a parcel resolved to two different
  paths, because that breaks the directory contract. It does not catch two
  findings that resolve to the *same* path and then write the same sentence
  twice — which is exactly what a survey list does when it records a corner
  building under both its street numbers (25 and 31-35 Water Street; 480-482
  Francisco and 81-83 Vandewater; 1623 and 1629 Pine). *Before rendering, count
  identical descriptions per page and merge them into one entry that names both
  numbers, marking the sibling's `publish.note`.*

- **An entry belongs to one date, and everything else in it is on the page under
  a date it did not happen.** A finding is written from a passage, and a passage
  in an environmental review walks a building through eighty years in four
  sentences — so the description arrives carrying a designation, a rating, a fire
  and a demolition under whichever year the extractor chose. On the page that
  becomes a timeline item dated 1986 that ends in 1998, which is simply false in
  the reader's eye. The Geneva Office Building shipped with eight items covering
  nineteen dated events; the corrected page has thirteen items, each one thing
  that happened on the date beside it. *Before publishing, list the years in each
  description and compare them with the entry's own `date`: two or more foreign
  years means the finding is really several findings, and the split belongs in
  the findings file, not just on the page.* The same pass catches the two other
  faults it travels with — **the report's argument** ("would have made it the
  first San Francisco landmark deliberately pulled down"), which is a
  counterfactual about a proposal and not a fact about the building, and **the
  date restated in the prose** that the timeline label already shows ("Designated a
  San Francisco landmark as the Geneva Office Building **in 1985**", on an entry
  dated 1985). Both are now `check.py --overlap` scans — *by its own date* — so the
  next batch is told before it publishes rather than after a reader finds it. The
  restatement is not this module's alone: **953 of the site's 7,764 timeline entries
  do it**, across almost every context-statement batch, and clearing them is its own
  sweep.

- **A campus is one parcel, and Golden Gate Park is one of them.** An
  institutional environmental review names its buildings, not their street
  numbers — Moffitt Hospital, Clarendon Hall, Simson African Hall, the Cathedral
  House — and the resolver has nothing to look up. What decides whether the batch
  resolves is one question: **does the report print an assessor block and lot, and
  is that block a single parcel?** Where it is, every building on the campus
  resolves onto the campus's own page and the whole institution gets a
  chronology: Laguna Honda (2842/7), Grace Cathedral's close (246/1), the Zoo
  (1 Zoo Road) and Golden Gate Park (1700/1, which is the de Young at 75
  Hagiwara Tea Garden Drive, the Academy of Sciences at 55 Music Concourse Drive
  and the Music Concourse together, and whose page on this site is 6101–6701
  Fulton Street). Where the block is many lots — the UCSF Parnassus campus, the
  University of San Francisco's block 1144 — nothing resolves and the findings
  stay unresolved, however well documented the buildings are. *Check the block
  against `sf-parcels` before deciding a campus batch is unresolvable: the park
  looked hopeless because EAS has no street called Academy Drive, and the block
  and lot the report printed on its own cover resolved all twenty findings.*

- **An environmental review's distribution list is a page of street numbers and
  not one of them is a fact.** Every one of these documents ends with the
  agencies, libraries, newspapers and neighbours it was mailed to, at their own
  addresses, and an extractor that keys on "a number followed by a street name"
  harvests forty of them per document — the Foundation for San Francisco's
  Architectural Heritage at 2007 Franklin Street appears in nearly every report
  in the source. Worse, the neighbours on that list are private individuals at
  their home addresses, which the privacy limits bar outright. *Key the extractor
  on a construction verb near a year — built, constructed, erected, designed by,
  demolished, opened — and not on the address; the address is what you look up
  afterwards.*

- **A parcel with two street frontages seeds under whichever street the finding
  happened to name.** `resolve_eas.py manifest` takes the street from the finding,
  so parcel 0766002 — the Civic Center courthouse block, which EAS holds as both
  400 McAllister Street and 401 Polk Street — produced a manifest row with
  `street_display: Polk Street` under `street_slug: mcallister-street`, and
  `seed-list` built a page titled "400–401 Polk Street" at
  `/tenderloin/mcallister-street/400/`. Nothing fails: `validate.py` passes, and
  the page contradicts itself in the breadcrumb. *After `manifest` and before
  `seed-list`, compare each row's street against the roll's `property_location`
  and fix the row where they disagree; the roll's is the address the assessor
  files the parcel under.*
  It recurs: the 1910 July–December manifest had three such rows in 56 (Pine for
  1005 Jones, McAllister for 856 Divisadero, Polk for 1688 Sacramento), every
  one a corner placed by hand, where the finding's street is simply the one the
  newspaper named first. *Corner placements are where to look.*

- **A caption's own numbers parse as addresses, and the year guard only fires
  when no street type follows.** The standing rule — a street number equal to
  the record's own year is not an address — is conditioned on the parse finding
  no street type, so it misses every case where the caption's next word happens
  to be one. A fundraising drive named for its year is the pure form: "1949
  Career Drive" in a record dated 1949-03-16 parses as number 1949 on Career
  Drive, and so does "1944 War Fund Drive". *Relaxing the condition was measured
  over every findings file before being wired in, and rejected: it removes four
  junk entries and two real published addresses — 1977 Bush Street in a 1977
  photograph, 2011 Folsom Street in a 2011 survey — where number and date
  genuinely coincide. Leave it. Step 3 refuses the junk for free, because there
  is no street in EAS called Career or War Fund, and an unresolved finding costs
  nothing while a lost page costs a page.*

- **A thousands separator is not a street number, and the test is the digit left
  of the comma.** "leader of 75,000 West Coast Longshoremen" yields *000 West
  Coast Longshoremen*; "20,000 Leagues Under the Sea" yields *000 Leagues
  Under*. Refusing every comma before a number would refuse the ordinary caption
  punctuation that precedes most real addresses ("Miyako Hotel, 1625 Post"), so
  the guard is `\d,` immediately left of the match and nothing else. *Four
  entries corpus-wide, all junk, none resolved — which is the point: measure the
  rule over `findings/` before wiring it, and a rule that changes nothing
  published is a rule you can add without a re-run.*

- **`digitalsf_extract.py` does not merge, so re-running a batch wipes its
  resolutions and publish marks.** It writes the findings file from the corpus
  every time. That makes a fixed extractor rule un-backportable: the three stale
  entries a new guard would have caught in `sfp-162.json` and `tail.json` stay
  where they are, correctly marked unresolved and rejected, because cleaning
  them up would cost every resolution and publish status in two large files.
  *Fix the extractor for the next batch, note the stale entries in the dossier,
  and leave the committed files alone.*

- **A collection's subject is not its addressed half, and the privacy limit is
  about the sentence rather than the shelf label.** Two DigitalSF collections
  were written off unread on subject matter and both were misjudged: SFP 179
  because it photographs a neighbourhood's people (its addressed records are
  shopfronts) and SFP 136 because it is a *portrait* collection (its three
  addressed captions are public figures at public buildings, all dead half a
  century, all already in published sources). What actually triggers the limit
  is a caption naming a living person and the home they live in, where striking
  the name leaves a household at a street number and nothing else — which is
  SFP 130 and only SFP 130. *Measure the addressed records before writing a
  collection off; the count that matters is not how many records name a person
  but how many name a person **and** a number.*

- **The renumbering guard is about when the *record* was written, not when the
  *fact* happened.** `resolve_eas.py` declines a pre-1910 date resolved on the
  EAS join alone, and it is right to: an 1895 newspaper giving 1895's number for
  an 1895 fire needs a cross-street check before that number means anything
  today. It is wrong for a modern document about an old building — a 1976
  National Register nomination giving 1976's number for an 1880 house — where
  the address is already today's address and the guard costs the fact for
  nothing. It refused 20 of one 54-document batch. *Set `extra.record_date` to
  the year the source was written; the tool skips the guard where that is 1910
  or later and still prints the assessor's year for the parcel into the method,
  because the guard's other error mode — a modern number pointing at a later
  building on the same lot — survives the exemption.* The block-and-lot
  exemption already in the tool is the same principle for records that hand over
  the parcel.

- **A listing's address and the building's address are not always the same
  thing, and a moved building is where they part.** Nine of the ten San
  Francisco National Register listings certified 8 March 1973 are Western
  Addition Victorians the Redevelopment Agency bought and physically moved
  rather than demolish; the NPS index carries the address they were moved *to*
  and the nomination's own "street and number" is where they stood when it was
  written, months earlier. Both are real, and they are two facts on two
  different parcels — the one the house left, and the one it arrived at. *Read
  the document's own header rather than trusting the index the batch was planned
  from, and where they disagree, record both.* The destination block and lot the
  form states is an intention, not a record: two of these name the same lot for
  two different houses.

- **A survey or nomination that dates a building by its water connection is
  giving you a proxy, and it usually knows it.** The 1973 Western Addition
  nominations all rest on "the San Francisco Water Department records show this
  building as being connected to the water system in ⟨year⟩", and several then
  quote the Junior League's *Here Today* giving a different year — 1884 against
  1875, 1876 against "late 1880's". *That is a conflict to record, not a range
  to average, and the water year is when the house got water rather than when it
  was finished. Say what the source says and set `conflict`.*

- **The assessor's `year_property_built` of 1900 is a placeholder, and the
  overlap scan cannot tell it from a real replacement.** Eight facts in one
  batch tripped "predates the building the assessor says is on the parcel", and
  every one of them was the roll giving a flat 1900 for a Victorian the
  nomination dates to the 1850s–80s. *Record the disagreement in the page's
  `unknowns` and publish; do not reframe the fact as being about a demolished
  building on the strength of a 1900. The flag still earns its keep — in the
  same batch it caught 848 Kearny, where the roll's 2005 is real and the
  International Hotel is genuinely gone.*

- **Seeding pages rewrites the neighbours, and `validate.py` will fail until you
  render them too.** Six new pages left 34 unrelated `index.html` files stale,
  because each carries a "nearby places" list that now names a page that did not
  exist. They are not in `scripts/render-backlog.txt` and nothing warns you.
  *After `seed-list`, run `validate.py`, feed its "run: … render ⟨path⟩" lines
  back to `seed_pages.py render`, and expect a diff several times larger than
  the pages you actually wrote to.*

- **A recorded range that splits across two parcels is not always a dead end:
  the assessor's own `year_property_built` can choose between them.** The
  resolver declines a range whose numbers sit on different parcels today,
  because picking one would be adjudicating. But where the record dates *two*
  buildings and the roll dates two parcels, the record has already chosen. St
  Joseph's Church nominates 1401–1415 Howard Street, which is 3517039 and
  3517040 today; the nomination gives a church of 1913–14 and a parish hall and
  rectory of 1906, and the 2025 roll gives 3517039 a build year of 1913 on
  25,867 sq ft and 3517040 a build year of 1908 on 11,375. *Two dates against
  two parcels is a match, not a guess — resolve by hand with `"by_hand": true`
  and put the arithmetic in `method`. One date against two parcels is still a
  decline.*

- **A "split" range can be one stray EAS row, and the roll's
  `property_location` says so.** 316-318 Laurel Street came back "numbers on
  different parcels" because EAS files 318 Laurel twice — on 1009028 with 316,
  and on 1009020 beside 306, a one-unit house. The roll's location for 1009028
  is "0318 0316 LAUREL": one two-unit building, the record's own. *Before
  accepting a split, read the roll location of each parcel; a parcel whose
  location spans the whole range is the building, and the other row is a
  stray.* Resolve by hand and name the stray in `method`.

- **Merged lots are found by adding up the lots the record measures.** Two
  Sacramento Street lots of 41.25 x 62 feet had no parcel at either printed
  number in 1976 terms; parcel 1009029, built 1977, is exactly 5,115 sq ft.
  Two 25 x 100 Belgrave Avenue lots are one 5,000 sq ft parcel of 1981. *Where
  a record prints dimensions and EAS has nothing at the number, sum the lots
  and look for that area on the block — it is a match the record makes, not a
  guess.* And write the by-hand resolution into the findings file before
  `resolve_eas.py manifest`: the resolver's point join had put 3480
  Sacramento on the 1965 apartment house next door, and a manifest built
  first would have seeded that page.

- **A modern document can still give a street number the city does not have,
  and the fix is to identify the building rather than repair the number.** The
  1978 San Francisco Civic Center nomination addresses the War Memorial Opera
  House as 309 Van Ness Avenue and the Veterans Building as 459; EAS holds
  neither, and holds 301 and 401 on one parcel whose sf-parcels range is
  301–401. `extra.record_date` turns off the renumbering guard for documents
  like this, which is right, but it does not make the number correct. *Where a
  document names a building and states the block it occupies, that is the check
  material — resolve on the name and the block, say so in `method`, and never
  quietly slide 309 to 301 as if it were a typo.*

- **A corner building addressed on both its frontages needs the second one in
  `extra.address_note_as_recorded`, or the resolver never looks.** The Pioneer
  Trunk Factory nomination is titled "2185–99 Folsom Street and 3180 18th
  Street". EAS has dropped every number in the Folsom range and holds 3180 18TH
  ST on a live parcel, and the resolver returned "no record" without a hint
  that the document had given a second address. The field existed but only fired
  where a finding also carried a `conflict`, which is the digitalsf case it was
  written for. *`resolve_eas.py` now reports the second address on every
  no-EAS-record decline, naming the parcel it lands on and leaving the
  by-hand call to the reader. Put the source's other frontage in that field
  whenever it states one.*

- **`urllib` against npgallery.nps.gov runs at about three minutes a document
  and `curl` at about one second.** Same host, same files, same machine: a
  42-document batch that should take three minutes was on course for two hours
  before the difference was measured. *On any bulk fetch, time one document with
  `curl` before writing a Python fetch loop around `urllib.request`, and if the
  gap is that size, shell out.*

- **A survey's block-and-lot column can be OCR'd wrong, and the neighbouring
  rows are the free check.** The Uptown Tenderloin nomination's inventory prints
  `540/11` for 76–80 Turk Street, and block 0540 is in the Western Addition with
  no Turk Street frontage at all — the digit is a misread of 340. What settled it
  was reading four rows either side: 34–48, 50, 62–64, 66–74 and 76–80 carry lots
  7, 8, 9, 10 and 11, the first row prints its block as `340/7` correctly, and
  the assessor's APNs for the published pages at those numbers are 0340007,
  0340008, 0340010 and 0340011. *An inventory is a sequence, so never resolve a
  single row's block and lot on its own — read its neighbours and check the run
  against the parcels the site already has. One row in isolation cannot tell a
  misread digit from a genuinely different block.*

- **Never guess a National Register reference number from the certification
  year.** 08001407 is the Uptown Tenderloin Historic District; 08000209, which
  is what guessing an early-2008 listing produces, is a real document that
  downloads with HTTP 200 and 154 pages of nomination for Johnston's Inn in
  Paris, Kentucky. Nothing about the fetch fails, and the PDF's own title
  metadata is the only quick tell. *Take every refnum from the NPS index query,
  and check the property name on page 1 before extracting anything — the
  dossier already says the index is the batch planner, and this is the second
  reason.*

- **A scanned inventory's block column fails systematically, not randomly, and
  that is what makes it safe to resolve around.** The Uptown Tenderloin
  inventory's 85 block mismatches were one substitution repeated: a leading 3
  read as 5 (`531`→0331, `524`→0324, `503`→0303), or dropped entirely (`52/3`→
  0352), or read as `H` in "31" (`H7`→317, `H9`→319) or as `$` (`$21`→321), with
  `!` and `l` for 1 and `O` for 0 in the lot. Resolving on the EAS address join
  and checking the printed block afterwards explained **84 of 85**. *Audit the
  whole set mechanically — single-character misread, or dropped leading digit —
  and read only the residue by hand. The one that did not fit was the document's
  own filing error (800-806 O'Farrell printed `520/14`, and parcel 0520014 is
  1780 Filbert Street in the Marina), and it stood out precisely because every
  other mismatch had a rule.*

- **A findings file's `conflict` entries are not automatically a page's
  `unknowns`.** The resolver recorded 73 conflicts on this batch and every one
  said the same thing — the record is filed under block 531, the address
  resolves to 0331009. Those are the OCR artefact above, not a disagreement in
  the historical record, and writing 73 of them onto pages would have presented
  a scanning fault to readers as something the sources disagree about. *Sort
  conflicts by what they are about before publishing them: a date the assessor
  disputes belongs in `unknowns`; a block-column transcription mismatch is
  bookkeeping and belongs only in the findings file.*

- **Re-extracting a PDF with `pdftotext -layout` proves nothing when the text is
  already `-layout`.** A whole class of damage here looked like collapsed
  columns, so the PDF was re-extracted to compare — and came back byte-identical
  (6,737 lines, 451,531 characters). The damage was in the scan's OCR, not in
  the extraction. *Diff the re-extraction against the committed `.txt` before
  planning any work around "bad extraction"; if they match, the text is as good
  as it gets and the fix is a resolver rule, not a re-fetch.*

- **In an inventory that lists a building's later names, a parenthesised name is
  a later name and the year is when that name was current.** 134-144 Eddy Street
  is dated 1907 and its first listed name is "Langham Hotel (1911)"; 71 of 477
  rows lead with a dated name. Writing "built as the Langham Hotel" would assert
  something the row does not say. *Only an undated leading name may be published
  as what a building was built as; a dated one is a later name and goes in
  `extra`, not into the sentence.*

- **The free prose after an inventory row's structured fields is where the
  people are, and a keyword privacy filter will not see them.** These rows end
  with sentences like "Jessie Hayman ran a house of prostitution here from 1912
  to 1917" and "Former tenant: Frank Capra, film director, 1921" — no "owner",
  no "resident", nothing a role-word filter matches. An extractor that ran to
  the end of the clause put both names into draft findings. *Cut an alterations
  or use clause at its first sentence boundary, and audit the output a second
  way: list every capitalised word-pair in the finished descriptions that a
  credit word did not introduce. In this batch that scan returned 40 pairs, 38
  of them building names and styles and exactly 2 people.*

- **Pulling a dated event out of a clause without removing it from that clause
  publishes the same event twice.** "Machine shop 1920 converted to garage by
  1929" became both a construction sentence still carrying the conversion and a
  separate 1929 alteration entry — the generic-beside-specific duplicate, on
  eight pages, and the overlap scan is what caught it. *When an embedded event
  becomes its own entry, strip its phrase from the clause it came from, and
  compare the two year-free — the captured phrase carries the year and the
  clause may not, so an exact-substring strip silently misses.*

- **A notable dead resident is not a presentation decision, and a run that
  files one as a question has left work behind.** This batch read eleven rows
  naming Dashiell Hammett, Frank Capra, Fritz Leiber, Sally Stanford, Miriam
  Allen de Ford, John Galen Howard, Isadora Duncan and two women the nomination
  cites to a published history — and took none of them, because the root
  `AGENTS.md` admitted "notable past residents already covered by published
  sources" while this module's rulebook said leave residents and occupants.
  Issue #310 settled it the affirmative way and both rulebooks now say so: the
  limit exists so this site can't be used to look somebody up or to launder a
  name out of a permit, and neither reaches the documented dead. *Take the
  notable past occupant whenever a published source covers them and they are
  plainly no longer there. What is still a judgement is only **where the fact
  lands** — a residency with a period is a `notable_residents` row, a use of the
  building or a dated event is a timeline entry — and that is a call a run
  makes, not a human.* The cost of having got this wrong once: 451 facts
  shipped in PR #309 and nine more waited two days in a `needs-human` issue.

- **Census the credited names before publishing them, because OCR damage hides
  in the singletons.** Grouping this batch's 228 distinct credits and matching
  every one-off against the repeated spellings surfaced `Albert W. Burgen` for
  Burgren, `H.C. Bauman` for Baumann, `Roussaeau & Rousseau` and `Rousseau &
  Rosseau` — each wrong once and right several times in the same document. *Fix
  only where the document itself spells it correctly elsewhere, leave
  punctuation variants alone, and leave a genuine ambiguity alone too: "Alfred
  W. Burgren" against "Albert W. Burgren" is two first names for one surname and
  choosing between them would be adjudicating.*

- **A resolution can land on one of the unit parcels its own method calls a
  condominium, and nothing declines it.** 19 Macondray Lane joined in EAS to a
  single active parcel, 0120076, so the resolver resolved it — while the same
  method sentence reported that the sibling row "19 A" falls on a point shared
  by 0120075 and 0120076, "which is what a condominium looks like". The city had
  split the three-unit building's lot into two unit parcels in 2009; the page
  would have been one flat. `resolve_eas.py report` now prints every resolved
  finding whose parcel is among the ones its own condominium note lists. It
  raises and does not decide, because the rule was measured first: four
  committed entries match, and one of them is 801 Market Street on airspace
  parcels 3705Z001–Z004, a building the site does want a page for. *Read that
  block of the report, and mark a unit parcel `unresolved` with `by_hand`.*

- **A batch that straddles a street the analysis neighborhoods divide on gets
  filed across the street.** Green Street is the Russian Hill / Nob Hill line
  on the 1000 block: the north side is Russian Hill and the south side Nob
  Hill, and the pages already on disk follow that. The resolver's nearest-page
  rule put 1809 Taylor Street (block 120, Russian Hill) under `nob-hill`
  because the nearest Taylor Street page was across Green, and 1025 Green
  Street (block 126, Nob Hill) under `russian-hill` because the nearest page
  was 1000 Green opposite. `--area-from-nhood` is not the fix where the site has
  settled its directories: measured over every page, 925 of 16,468 sit in a
  directory other than their parcel's analysis neighborhood where that
  neighborhood is also a directory the site uses — Financial District pages the
  assessor calls Chinatown, Dogpatch pages it calls Potrero Hill — and those are
  deliberate. *Before seeding, list each new page's directory against its
  parcel's `analysis_neighborhood` and read the disagreements; on a boundary
  street, the side of the street decides.*

- **An owner can be the notable occupant, and "owners are out whatever their
  era" is about ordinary owners.** The Russian Hill district nominations name
  the first owner of nearly every house — a harness maker, a widow, a lumber
  clerk — and those stay out. But the same nominations name, as owners, a
  District Attorney of the graft trials and the Mooney case, the merchant whose
  name the Feusier Octagon House carries, the confectioners' supplier A. P.
  Giannini made an early Bank of Italy investor, and Paul Verdier of the City
  of Paris, after whom 1001 Vallejo Street is still called the Verdier Mansion.
  The root AGENTS.md's test is "whoever the building is known for" where a
  published source covers them and they are plainly gone, and each of these
  passes it. *Ask whether the person is independently notable or the building
  bears their name — not whether the sentence calls them the owner.* The client
  of a lost house who is neither (Myron Hunt's client at 1715 Taylor Street) is
  left out, and so is his name on the wall that survives him.

- **A record with no street number can still resolve, when it names the
  building standing over the site.** The evidence bar refuses cross streets and
  metes and bounds, and that is right for a record that only *locates* itself.
  It is not the same case as a record that *identifies* a building: the Apollo
  storeship's nomination has no address at all and says the wreck lies under
  "the former Federal Reserve Bank of San Francisco building" at Battery and
  Sacramento, which is one APN with one roll row; the Niantic's puts its
  excavation in the construction at Clay and Sansome in 1978, and EAS holds one
  address on that corner, on a tower the roll dates to 1981. Both were resolved
  by hand with the named building in `method`, and both descriptions frame the
  fact as the site before. *A named, still-standing building is check material
  like a lot dimension; a corner on its own is not.* Where the record then
  contradicts itself about which corner — that nomination says northwest in its
  heading and southwest in its description — the disagreement goes in the
  page's `unknowns` and the parcel comes from the building, not the corner.

- **Federal, military and Port land is a standing hole in EAS, and it is worth
  knowing before a batch is planned rather than after it is read.** Of
  seventeen National Register nominations read in one batch, three could not
  reach a parcel for this reason alone: a lighthouse with no number, a naval
  commandant's house at 1 Whiting Way on Yerba Buena Island where EAS holds 15,
  20, 25, 50, 61, 71 and 81 Whiting Way and none of them carries a parcel
  number at all, and a pier on the Embarcadero where EAS's numbering starts at
  5 and there is no PIER street. Thirteen findings, read and written and
  unresolvable. *Check EAS for the street before extracting a document about
  the Presidio, Treasure Island, Yerba Buena Island, Fort Mason or the piers* —
  the pass is still worth doing, and the coverage note should say why nothing
  landed.

- **A campus or complex prints its parcel and not its address, and the acreage
  is the check.** A district nomination for an institution names buildings,
  not street numbers, and the one address on its form may be dead — the
  Southern Pacific Company Hospital's 1400 Fell Street has no EAS record and
  the nearest surviving numbers are on the next block. What it does print is
  "Lots 2 and 3, City block 1206" and "2.5 acres", and those two lots are the
  only active parcels on the block, their areas summing to 2.51 acres.
  *Resolve on the printed parcel, confirm with the stated acreage, and then
  work out which building sits on which lot from the roll* — storeys, units and
  the entrance the last rehabilitation moved.

- **`resolve_eas.py manifest` only knew the streets the findings named, so a
  by-hand resolution onto a different street wrote the wrong street beside the
  path's slug and no coordinates at all.** The tool already corrects a
  readdressed building from the parcel's own EAS rows, but those rows are
  fetched per street name taken from the findings; a campus nomination headed
  "1400 Fell Street" and placed on 333 Baker Street had no Baker Street rows to
  correct it with, and the manifest came out `street_display: "Fell Street"`
  under `baker-street/333/`. `load_city` now adds the street of every
  resolution's `eas_address` to the fetch set. Measured first over every
  findings file on disk: 33 files have at least one such street, and re-running
  `report` on a whole batch before and after the change printed no difference.

- **On macOS, `sed 's/[ \t]+/ /g'` deletes every letter t.** BSD `sed` does not
  read `\t` inside a bracket expression as a tab, so the class is space,
  backslash and `t`, and a whitespace-squeezing pass turns "the Statement of
  Significance" into "he S a emen of Significance". It looks exactly like a
  damaged scan, and the first nomination of the 2000-2015 run was nearly
  written off as bad OCR on the strength of it. *Squeeze with `tr -s ' '`, and
  when a whole text layer looks mangled in one consistent way, suspect your own
  pipe before the document.*

- **Ask whether a building has a page by its parcel, never by the source's
  address.** A page lives at the lowest number on its parcel, sometimes on
  another street: the Haas Candy Factory at 54 Mint Street is
  `mint-plaza/14/`, the Colombo Building at 1-21 Columbus Avenue is
  `columbus-avenue/7/`, the Mutual Savings Bank at 700 Market Street is
  `kearny-street/1/`. An `ls san-francisco/*/<street>/<number>` before
  resolving reported all three as missing, and planning around that would have
  seeded duplicates and skipped the overlap scan. *Resolve first, then read
  the page at `resolution.path`.*

- **Test a whole group before generalising a fetch failure from one item.**
  A dossier recorded that nine-digit National Register reference numbers serve
  a PNG placeholder instead of a PDF, from one test on 100008228. A ranged
  request against all fifteen found the seven certified 2017-2019 serve PDFs
  and only the eight from 2020 on do not — so a batch had been written off
  that was one session's work. *A `curl -r 0-200 -w '%{content_type}'` over
  every item costs a minute.*

- **A statement's inventory of existing designations carries the statement's
  date, not the designation's.** The North Beach context statement's regulatory
  chapter lists every landmark, National Register listing and state point of
  interest in its area, with numbers and no dates, and the extraction dated all
  seventeen rows to the statement itself: 2018. Fifteen went onto pages as "2018 ·
  Listed as …" — the Old Ohio Street Houses (1979), City Landmark No. 5 (1968),
  and the Paper Doll, whose landmarking in 2019 came *after* the date it was
  given. The nomination run of 2026-09-18 caught it only because it arrived
  with the real certification date for two of them. *A listing that the source
  reports rather than makes has no date from that source: take the date from
  the register that made it — the NPS index's `CertDate` for the National
  Register, DataSF `97yj-54sx`'s `yeardesignated` for city landmarks, the
  Office of Historic Preservation's listed-resources register for state
  listings — and where none has one, leave it off the timeline.* The same
  trap has a quieter form in the entries built from the statement's reprint of
  the 1982 survey: they are dated 1982 and name the landmark number the row
  carries now, so 7 Columbus Avenue read as City Landmark No. 237 twenty years
  before it was one. Those clauses were removed on 2026-09-18 wherever the
  designation postdates 1982.

- **An archive whose pages are walled can still hand over its bulk dump.**
  In September 2026 every per-page and API route on Chronicling America —
  `…/lccn/<lccn>/<date>/ed-1/seq-N/ocr.txt`, the `loc.gov` JSON search, each
  batch's `BATCH.xml` — answered with a Cloudflare challenge (403, 429 or a
  308 into `tile.loc.gov` and a 404). The bulk OCR tarballs at
  `chroniclingamerica.loc.gov/data/ocr/<batch>.tar.bz2` downloaded whole, one
  ~800 MB request per batch, and the plain directory listings under
  `data/batches/` answered too, which is enough to map every batch to its
  titles and years. One tarball got a 429 and came through on a retry ninety
  seconds later. *Before calling a digitized archive closed, look for the dump
  the archive publishes for mirrors.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))

- **`manifest` seeded pages for findings the run had declined.** It picked
  every resolved finding whose page did not exist, so a 1911 sale on a parcel
  rebuilt in 1963 would have created a page carrying nothing from the batch
  that made it. `build_manifest` now skips `publish.status: "declined"`.
  *Record the declines before running `manifest`.*

- **Write a page's `data.json` back in the format it came in.** Pages on disk
  are indented by one space or two, and some escape non-ASCII. A publisher
  script that dumps every page with `indent=2` turns a one-line addition into a
  700-line diff on every one-space page, and sorting `historical_record` moved
  entries nobody had touched. This was paid for in at least five runs and
  written down four times before the 1975 minutes run paid it again (three of
  22 edited pages). *Use `research/tools/pagejson.py` — `load` returns the
  page and its format, `save` writes it back the same way — and append new
  timeline entries rather than re-sorting; the renderer orders them.*

- **A building's name in the record places what its street number cannot.**
  Six findings in one newspaper batch resolved on `3tsw-4idn`'s `name` field
  and nothing else: stores "in the Flood building" at Market numbers EAS no
  longer holds, a "Bancroft building, 736 Market" that Planning puts at 725
  (736 is the 1912 Bankers Investment Building, which the same section
  announced two months later), and two apartment houses given only by their
  corner. Planning's names are free to fetch whole —
  `3tsw-4idn.json?$select=apn,name&$where=name is not null&$limit=50000` is
  4,420 rows — so grep that file for every building the record names before
  writing one off. The same check caught a misprint: "the Sachs building, 110
  Geary" lands on a 1984 building Planning calls the E. Simon Building.

- **A dossier's "Remaining" row is prose, and prose goes stale.** The
  sf-context-statements dossier's `Remaining` line named the Market & Octavia
  document as "still to acquire" (referring to issue #115) three weeks after a
  different batch, `market-octavia-survey-forms`, had already answered #115 and
  a sibling batch, `market-octavia-hcs`, had already read the context statement
  itself cover to cover — appendices, narrative and all — and published 425 of
  its 496 findings. Nothing had re-checked the sentence since. A 2026-09-22
  session downloaded the same 136-page PDF, parsed the same two appendix
  tables, resolved 202 addresses and got as far as writing a findings file
  before `check.py --peek` on a neighbouring batch surfaced the duplicate.
  *Before starting a mining pass, check the source's own "Findings files" list
  (or `findings/INDEX.md`) for a batch that already names the document you're
  about to acquire — not just the "Remaining" sentence next to it.* A `grep -i
  <document name>` across the dossier catches it in one line; the register's
  prose summary is written once and not guaranteed to be re-derived.

- **Two different active parcels can carry the same lowest EAS number, and the
  resolver's path never notices.** 501 Grove Street is EAS's lowest number on
  *both* parcel 0807001 (501–503 Grove) and parcel 0807001A (501–505 Grove /
  416–418 Ivy, a corner lot). `resolve_eas.py`'s lowest-number rule computes
  `grove-street/501/` for a finding on either parcel, with nothing to say the
  path is already spoken for by the other one — a 2026-09-22 batch wrote two
  findings about 0807001A onto the page the site had already built around
  0807001. `check.py` catches one parcel resolved to two paths; it does not
  catch two parcels resolved to the same path, because it groups by APN, not
  by path. *After publishing to a resolver-computed path, confirm the page's
  own `apn` matches the finding's `apn`* — a one-line check
  (`json.load(open(path/"data.json"))["apn"] == finding["resolution"]["apn"]`)
  over every resolved finding — before trusting a batch that touches parcels
  sharing a block. Where they collide, the second parcel has no page to write
  to and needs a person: this module doesn't yet have a rule for which of two
  same-numbered parcels gets the page.

- **`python3 scripts/validate.py` does not check `corpus.jsonl` is current —
  CI's `validate` workflow does, and it fails on a diff, not a description.**
  A 2026-09-22 batch ran `build_site.py` once after seeding new pages, then
  wrote `historic_survey` data into 373 more `data.json` files and re-rendered
  only those pages with `seed_pages.py render` — which keeps `index.html`
  correct but never touches `corpus.jsonl`, a separate derived file
  `build_site.py`'s own corpus-index step writes. Local `validate.py` passed
  (`OK — N page(s) pass the contract`) both before and after, because it
  checks the rendering contract, not this file; the PR's `validate` GitHub
  Actions check caught the stale `corpus.jsonl` and failed with a raw JSON
  diff, which took a run of the actual workflow to see, not a local rerun of
  the tool named in its message. *A publish pass that touches
  `data.json` after the run's own `build_site.py` call needs to run
  `build_site.py` again — not just re-render the touched pages — before the
  final commit,* per [RUNBOOK.md](RUNBOOK.md)'s own "Before you commit" step;
  skipping straight to `seed_pages.py render` for a small edit list is the
  trap.

- **A newspaper's building news gives corners, not numbers, and the 1911 run
  left all of it unresolved.** The best entries in a real-estate section — new
  construction with its architect, contractor and cost — locate the building as
  "the southeast corner of Ellis and Jones" or "25 feet south of Mission", so
  `resolve_eas.py` reports them unplaceable and a run that stops there loses its
  architect credits. The 1912 batch placed 19 of 27 by hand, and the lot area
  did the work: "55 by 87:6" against a roll `lot_area` of exactly 4,812.5 on a
  hotel built in 1913, "60x75" against 4,499 on the parcel next to the Mission
  corner. Five of the placements landed on pages that already credited the same
  architect from another source (Herman Barth, Nathaniel Blaisdell, Albert
  Pissis, Applegarth, Frederick Meyer) — confirmation the method works, and a
  hint that the rest are right. Two traps: a quadrant computed from a
  centroid is wrong often enough that the tool no longer prints one, and a
  parcel whose newest roll row is years old (0349001, last on the 2013 roll)
  has been replaced — the corner's page is under the new parcel's number.
  *Run `research/tools/corner.py` on every corner a batch names, and match on
  lot area and year before the corner word.* See RUNBOOK.md step 3.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))

- **Run `corner.py` over the whole batch, then match lot areas in bulk.** The
  1910 July–December batch had 286 corner, offset and block-face entries.
  Running `research/tools/corner.py` once per entry into a scratch directory
  and comparing each record's lot ("46x137:6", "62:6x106:3") with every listed
  parcel's `lot_area` to 4% turned up 31 area-and-year matches from 112 entries
  that give a lot size, in a minute. Most of the 54 hand placements came from
  that list or from a Planning building name the listing printed (Masonic
  Temple, Head Building, Tin How Temple / Sue Hing). Entries with no lot size
  rarely placed. *Script the lookups; spend the reading on the candidates.*
  The script is now the tool: `research/tools/corner.py --batch FILE` takes
  one JSON line per record (streets, lot, year, and `to` for a block face) and
  prints only the lot-area matches, each with its frontage measured from the
  block's end on the sf-parcels shapes ("front 183-229 ft from POWELL" is the
  Grant Hotel's lot, which the 1910 record puts 183 feet west of Powell). The
  measurement uses the lot's own edge as the street's axis: the axis between
  two EAS crossing points is skewed by up to 20 degrees, enough to add a lot's
  depth to its frontage. 168 entries took under five minutes in #407.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))

- **A batch's notes say what it meant to take, not what it took.** Both 1910
  *Call* batches wrote that they had taken every entry naming an architect;
  re-reading the same 162 pages under #407 found C. A. Meussdorffer's list of
  six buildings, Frederick H. Meyer's Sather Building, Rousseau's Buena Vista
  Avenue house and the German House's two 1910 notices in neither file. *Before
  writing a "left for later" line, count what the selection rule should have
  caught against what the file holds; a re-read of a source's pages is cheap
  next to a missed architect.*

- **On a grid of avenues, the assessor block tells you the side of the street.**
  "The west line of Eighth avenue" is the east frontage of the block between
  Eighth and Ninth (block 1368), and the east line is block 1367. Two lots
  facing each other across an avenue come back from `corner.py` with the same
  frontage measurement and the same area; the block number, not the address
  parity, is the quick way to pick the side the record names.

- **`corner.py --batch` in corner-only mode dropped the corner lot itself.** A
  record with a quadrant and no lot or offset lists only the parcels its EAS
  crossing estimate puts in that quadrant, and downtown that estimate sits a
  lot's width off: at Geary and Jones the lot addressed on both streets (552
  Jones / 595 Geary) was filtered out as the wrong side, leaving the next lot
  (585 Geary) as the only fit for a 1913 record. The batch now keeps any lot
  addressed on both streets and marks it `WRONG SIDE` for you to read. *Before
  accepting a corner-only placement, run the corner unfiltered
  (`corner.py A B --year Y`) and look for the lot on both streets.* And a
  corner with no lot is placed only on a second check — the storey count the
  record prints, a Planning building name, or a credit the page already has:
  the roll year alone fits two or three parcels on most downtown corners.
  ([sources/architect-engineer-california.md](sources/architect-engineer-california.md))
- **`corner.py --retest` tested a block face as a corner.** "Montgomery,
  between Post and Sutter" with no quadrant fell through to the reach test and
  came back `DISAGREES` for a lot mid-block whose area matched to the foot.
  Write the far street into `extra.to_street_name` and the re-test now asks
  whether the parcel lies between the two crossings instead.
- **Corner lookups miss the middle of the block, and offsets were being
  thrown away.** The 1911 batch's "south side of California between Hyde and
  Leavenworth" and "147 feet east of Polk" were out of `corner.py`'s 60 m
  radius, and the 1913 brokers' columns give most sales as "the north line of
  Twenty-fourth street 155 feet west of Noe" — 37 of 59 findings had no
  number. `corner.py --to` now lists a whole block face, and measuring the
  offset on the sf-parcels shapes placed four of them outright (the lot
  beginning 155 feet from Noe is 4026–4030 24th, roll 2,850 sq ft against the
  record's 25 by 114). *Measure the offset; where it lands on no lot line, or
  disagrees with the lot, say which and don't choose silently.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **The privacy limit binds `raw.text` too, and a realty column puts the
  person between the address and the price.** "Lot and improvements at 1571
  Sanchez street for James Kelly; $2,500" — a fixed-length quote from the
  address runs straight through the name. In the 1910 *Call* batch about 30 of
  172 raw spans would have carried a private buyer, seller, lessee or owner.
  *Read every raw span before the resolver runs; stop the quote before the name
  or splice two fragments with " ... ", and keep the name out of `extra` too.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A construction notice is `kind: construction` (or `building contract`), not
  `building`.** `check.py --overlap` flags any finding dated the parcel's roll
  year as "not about it going up" unless its kind says it is, and 13 plans and
  contracts in one batch came back flagged under `building`. The kind also
  decides how the page's timeline reads, so it is worth getting right at
  extraction, not after the scan.
- **`corner.py` can miss the very parcel you want, when EAS lists it under only
  one of the two streets.** The Women's Building (the Mission Turnverein, 3541
  18th) sits at 18th and Lapidge and never appeared at that corner; its page did.
  *For a named institution, grep the pages on disk for the name or the street
  block before concluding the corner has been rebuilt*, and check the lot area
  against the record (8,903 sq ft against 93:8 1/4 by 95 settled it).
- **Take the page's number from EAS, not from the parcel map.** A path typed
  by hand from the offset parcel's sf-parcels range (4028) disagreed with EAS's lowest number on the parcel
  (4026); the seeder followed EAS and `check.py` flagged the finding.
  *Take the page's number from EAS, not from the parcel map.*
- **The Chronicling America bulk tarballs are not named what the dossier's
  batch table shortens them to.** `chroniclingamerica.loc.gov/data/ocr/` holds
  them as `curiv_<name>_ver01.tar.bz2` — the dossier's table drops the
  `curiv_` prefix and `_ver01` suffix for readability, but the fetch URL and
  the `tar tjf` listing both need the full name. Confirm with `curl -I` before
  queuing four ~1 GB downloads on a guessed name.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **`tar --wildcards` needs `--no-anchored` (or a leading `*/`) when the
  archive's paths don't start with a wildcard-eligible segment.** Extracting
  `sn85066387/1910/*.txt` from a Chronicling America batch with plain
  `--wildcards '*/sn85066387/1910/*.txt'` matched nothing and exited
  non-zero, because the archive's own paths start directly with `sn85066387/`
  — there is no leading segment for the first `*` to eat. `tar xjf FILE -C
  DIR --wildcards --no-anchored 'sn85066387/1910/*.txt'` matches the pattern
  anywhere in the path instead of only at its start, and this is also the
  fix when a first attempt with `--wildcards` alone silently extracts
  nothing: it fails fast (seconds), not silently, so a re-run costs little,
  but a background job piping into `tail` hides the exit code — check
  `$?` or the extracted count before waiting on a second multi-GB tarball
  with the same broken pattern.
- **`corner.py --batch` gained an offset-only match mode (#412): frontage
  start against the record's offset, roll year against the record's year,
  no lot required.** Building-news paragraphs that give a corner and a
  distance but never a lot ("137 feet east of Sansome") were unplaceable by
  the existing lot-area match, which needs a `lot` field to compare against.
  The fix reuses the same `front_span` measurement the `to` block-face mode
  already computes: when an entry's JSON line has `offset` and `to` but no
  `lot`, it matches parcels whose measured frontage start is within 4 ft of
  the offset *and* whose roll `year_property_built` is within 2 years of the
  record's year — both required, because frontage start alone repeats every
  25 feet down a block of regular lots and the lot-area check that normally
  rules those out isn't available. Of 122 corner/offset-no-lot entries in one
  1910 batch, the new mode placed 19 by hand, all of them on parcels where it
  was the *only* candidate within tolerance — a useful cross-check in itself,
  since an offset ambiguous between two adjacent lots (the same shape,
  25 feet apart) correctly returns none.
- **EAS's `street_name` field holds the bare ordinal for a numbered avenue,
  with no `AVENUE`/`AVE` suffix and no zero-padding above one digit.**
  `corner.py`'s batch mode queries `street_name` alone (it does not filter
  `street_type`), so `"06TH AVENUE"` and `"5TH"` both return zero rows where
  `"06TH"` and `"05TH"` succeed — single-digit ordinals need the leading
  zero (`04TH`, not `4TH`; but `24TH` needs none, already two digits) and an
  avenue's `AVENUE`/`AVE` never belongs in the query string. A newspaper's
  own street name sometimes needs an alias too: Dupont Street is Grant Avenue
  today and "First Avenue" is Arguello Boulevard, both pure renames, and
  `corner.py` has no alias table of its own — resolve the record's name to
  today's before building the batch line, and keep the record's own spelling
  in the finding's `extra` for the citation. 47 of 122 batch lines in one run
  needed a same-street correction (wrong end of the block face given as
  `to`, not a spelling fix) before any of this, so build the batch file,
  spot-check a `crossing()` call per street pair for a same-point or
  no-crossing failure, and fix the geography before reading the batch's real
  output — a batch run against bad geography returns confident-looking
  "no parcel" lines that are indistinguishable from a genuine miss.
- **This container ships without Poppler or Tesseract, and that is not a
  blocker.** An earlier article-10-landmarks session filed "OCR setup" as a
  `needs-human` issue (#437) and stopped with 44 of 50 reports unread. `apt-get
  install poppler-utils tesseract-ocr tesseract-ocr-eng` takes a minute and
  commits nothing, so it is not new tooling. When running several OCR workers
  at once, set **`OMP_THREAD_LIMIT=1`**: without it each Tesseract spawns a
  thread per core and four workers took 70 seconds a page instead of 2. 1,500
  scanned pages took about 40 minutes at 300 dpi with three workers. *Before
  filing an environment blocker, try installing the tool for the session.*
- **An issue asking to publish findings that exist only on a closed branch is a
  pointer, not a queue.** #438 asked a later run to publish eleven "resolved"
  landmark findings, but the PR carrying their findings file (#439) had been
  closed unmerged, so `check.py --stats` on `main` showed nothing open, and the
  issue's table was itself wrong in places (a page filed under the wrong
  neighbourhood). The findings had also been read only from text layers. The
  run redid the batches from the PDFs instead of reviving the branch. *Before
  building on another session's work, check the PR that carried it: a
  closed-unmerged PR means that work was declined, and a "publish these" issue
  pointing at it does not change that.*
- **The landmark list's APN can itself be the stale one.** The existing advice
  — look the landmark number up in DataSF `97yj-54sx` and compare its APN with
  the parcel the join chose — assumes the list is current. For the Article 10
  reports it was not, three times among 100: the Gas Light Co. building's APN
  was retired in August 2025, the Hallidie Building's list APN carries no EAS
  address while the roll puts the 1917 building on the neighbouring lot, and
  Sunnyside Conservatory's list APN is now the private house the conservatory
  shared a lot with until about 1970. A page-by-APN join therefore missed
  pages that already existed. *When the list and the address join disagree,
  look both parcels up in `sf-parcels` (retired? active with no EAS address?)
  and read the roll's build year before choosing; neither source outranks the
  other by default.*
- **A report's own day is "current".** Historical reports name people in the
  present tense of their own date: the Landmarks Board's 1968–1977 case
  reports open with an OWNER line, and their histories run up to the people
  then living in or running the building ("the present owners, who are to be
  commended for their restoration", "now Mrs. Randall"). Those people are the
  current owners and occupants this site must not name, even though the
  document is fifty years old. The carve-out for past residents needs the
  source to put the person in the past — a death date, "until 1916", "lived
  here from 1877 to 1895". In LM001–LM100 that line took 38 named past
  residents and left out every OWNER line, every post-1950 buyer, and the
  artists a 1968 report treated as alive. Where the building is known by such a
  person's name (the Belli Building), the landmark's official name can still
  be printed; the timeline entry does without the name.
- **Count the documents read against the index before resolving, not at the
  close.** A batch of a hundred reports read over several hours in one notes
  file lost one: LM140, the High School of Commerce, was never written up, and
  it surfaced only when the coverage figure for the findings file was being
  computed — after resolve, publish and a full build. It was compiled on its own
  and appended, which cost a second publish pass and a re-render. *When a batch
  is read from a list, diff the list against the documents that have notes (or
  an explicit "nothing new" line) before compiling; a report with no entry at
  all is a skipped report, not an empty one.*
- **A page's architect credit can be the architect of an alteration.** The
  Mark Hopkins Hotel's page carried `building.architect: Timothy Pflueger`,
  set from a context-statement row about the 1939 Top of the Mark lounge; the
  hotel is Weeks & Day's. Publishing only "if not already set" would have left
  the wrong credit standing beside a report that names the right one. *Where a
  primary source's construction credit disagrees with the page's, find what the
  page's credit came from; an alteration's designer is a timeline entry, not
  `building.architect`.*
- **A highlighted table row is where OCR fails, and the page image is one URL
  away.** The Bayview Hunters Point EIR's survey matrix shades every row that
  changed since the previous survey; the DjVu text layer turns those rows —
  most of the table — into strings like `Kf'VKipncp` and `lo^U`, addresses
  included, while the unshaded rows read cleanly. Coordinates don't help: the
  words themselves are wrong. The Internet Archive serves every leaf as an
  image at `https://archive.org/download/<id>/page/n<leaf-1>_w2400.jpg`
  (`_rot270` for a table printed sideways), and a 250-row matrix read off six
  of those images in one pass. *Before reconstructing a table from OCR, look at
  one leaf's image; where the OCR is noise, transcribe the image.*
- **A report's count is not a report's list.** The Van Ness Avenue Plan EIR
  says 47 buildings in its study area are significant and prints none of them
  — the list is in the Heritage survey it cites. A dossier carried "the Van
  Ness 47-building list" as unmined material for a week. *Before naming a
  table as remaining work, find its first row.*
- **The *Call*'s Building Contracts list was daily, and a heading search finds
  half of it.** The dossier had it as weekly; 1911 has it in 286 page-blocks.
  Its heading is mangled past recognition on many days (`nnlldlnjc
  Contract*`) or lost in interleaved columns, so a heading search alone missed
  whole days, and a pass on the entry's own shape (`with CONTRACTOR—WORK …
  line of …; $AMOUNT`) missed others — 329 of the heading pass's entries were
  not in the shape pass's output. The union of the two is what was read. *For a recurring
  column, search on the entry's shape as well as its heading, and count what
  each pass finds that the other did not.* Then read, don't parse: a location
  regex got under a third of the OCR'd entries through; reading the blocks
  into fields got all of them.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **`corner.py --batch` takes `dir`, and a single candidate still needs its
  side checked.** A contract says "183 W of Guerrero" and never names the far
  street, so `dir` measures the block face along the street's own axis from
  the crossing. Of 242 entries that came back with exactly one parcel matching
  roll year and offset, 58 had it on the other side of the street — lots face
  each other at the same offset. *Check each candidate's EAS point against the
  side the record names (the perpendicular to the street's fitted axis) before
  calling it placed, and refuse a storey count off by one and a half or more.*
- **A street-name alias keyed on the name alone crosses streets and avenues.**
  First Avenue is Arguello Boulevard and First Street is downtown's; an alias
  table mapping `FIRST` put downtown contracts on Arguello. The same holds for
  every numbered street and avenue pair EAS files under one name (`27TH` is
  both). *Carry the record's street type through to the alias.*
- **EAS files a numbered street and avenue under one name, so `corner.py`
  must be told which.** `08TH` holds both Eighth Street and Eighth Avenue, and
  a building contract prints both. `corner.py` now takes a trailing EAS type
  (`"a": "08TH AVE"`), and the 1912 contracts carried the printed type through
  to every batch line; a numbered cross street printed with no type ("70 W of
  Fifteenth") was tried as both and kept only where exactly one meets the main
  street. *Never build a batch line from a numbered name alone.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **Fan a long reading pass out to parallel readers with one written spec.**
  The 1912 contract lists were 1.1 MB of OCR in 507 blocks; twelve readers
  working from one field spec read them in about ten minutes, and the spec's
  privacy rule (private owner null, `raw` starts at "with") held in all twelve
  outputs. What the spec didn't pin down drifted: one reader put a corner lot's
  frontage first, another kept the printed compass order, and cross-block
  reprints came back with an OCR digit different in the amount, so a reprint
  key on the amount missed them. *Write the dimension order and the reprint
  rule into the spec, and key reprints on contractor, street, offset and lot,
  not the amount.*
- **`git clean` leaves the gitignored `index.html` of a seeded page behind,
  and `seed-list` then counts the directory as an existing page.** Undoing a
  seed with `git clean -fd` removed each new page's `data.json` and left its
  `index.html`; the re-seed reported "created 0, left 94 existing" and the
  publish found nothing to write to. *To undo a seed, remove the page
  directories whole (they hold only generated files and the `data.json`).*
- **A publish script must insert, not re-sort.** Re-sorting a page's whole
  `historical_record` after appending reorders entries earlier runs placed by
  hand (a date range, an undated row), and the diff hides the one line the
  run added. *Insert the new entry before the first later date and leave the
  rest where it is.*
- **Trimming a located block loses the column where an advertisement splits
  it.** The 1912 trim — cut each block at the first long gap between dollar
  amounts — read cleanly there and cost 27 entries in 1913, where the column
  resumes mid-sentence after railway timetables and steamship notices, and
  once runs a second list lower on the same page. *After reading the trimmed
  blocks, sweep the untrimmed spans for contract paragraphs outside them,
  and count what the sweep finds.* ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A corner's lot is the parcel addressed on both streets; a radius around
  the crossing proves nothing.** `corner.py` estimates the crossing from EAS
  points, and it can sit 100 ft off the corner, so a candidate's distance
  from it neither confirms nor refuses one. The parcel EAS addresses on both
  streets is the corner lot. *And an alteration is to an older building:
  match it on the corner lot, never on a roll year near the record's.*
- **On the corner lot itself, `corner.py`'s WRONG SIDE is an artefact.**
  The crossing estimate is the midpoint of the two streets' nearest EAS
  points, and where both belong to the corner parcel (2301 Folsom and 3187
  19th, 1906) that midpoint sits inside it, so the quadrant test calls the
  true SE corner lot the wrong side while the centreline test passes. And the
  single-corner listing's 60 m radius can omit a corner lot the `--batch`
  mode examines (1099 Masonic at Page). *Settle the quadrant from the parity
  of the EAS points on each street's two sides; read the batch result, not
  the listing, before saying a corner holds nothing.*
- **EAS can name a retired parcel.** 1401 Howard Street joins in EAS to
  3517035, retired in 2018 for 3517039, the parcel St. Joseph's Church's page
  already carried; 2222 Broadway joins to 0564024, retired into the school's
  0564070. A resolution keyed on the EAS join alone would have put each fact
  on a second, impossible page. *Before writing a hand resolution, confirm
  the parcel is active in sf-parcels and look for a page on the same path.*
- **Landmarks fail the roll-year test; look them up by name.** A tax-exempt
  parcel may have no roll row at all, and an old one carries the 1900-era
  placeholder, so a contract for the Flood residence, St. Joseph's Church or
  the Exposition Auditorium never matches "a roll year near 1913". *Where the
  entry names the building or its owning institution, find its page by name
  and place it there by hand.*
- **An entry carries one citation, so it names only what that issue
  printed.** Folding a building's later trade contracts into its general
  contract's sentence ("plumbing followed in November") reads well and leaves
  the later facts uncited — the audit caught five. *Fold by declining the
  later contracts, or give each issue its own entry.*

- **Write one dated fact per entry while reading, not after `--overlap`.** Long
  modern reports tempt a reader to compress a building's history into one rich
  paragraph dated by its construction — the bank's founding, its move, the fire,
  a merger — and `--overlap`'s "by its own date" scan then flags a third of the
  batch. Article 10 batch 3 needed 26 splits after compiling, batch 4 needed 27
  even with the lesson in hand. Splitting after the fact costs a second pass
  over every note and loses the reader's sense of what the source actually
  dated. *When a sentence in a note needs a second year, it is a second
  finding: write it as one then. Birth and death years belong in the period,
  not the prose.*
- **A landmark number quoted by a context statement is not the landmark
  number.** The Bayview Hunters Point Area B statement gave 900 Innes Avenue as
  "City Landmark No. 260, the Dircks Residence"; the page carried that in its
  `city_landmark` row until the designation report (No. 250, the Shipwright's
  Cottage) arrived. *Take `city_landmark` numbers only from the city's own list
  (DataSF `97yj-54sx`) or the designating document. An audit of every page's
  row against the list by APN is a two-minute script; one run found this case
  and nothing else.*
- **A newer source can show that an older page names a current resident.**
  22 Beaver Street's page named the couple who restored the house, out of a
  2022 context statement; the 2019 designation report says the wife "still
  lives there". Neither source broke the rule on its own terms — the statement
  never said she was living there — and the page did. *When a run reads a
  building's fullest history, grep the page for every person it already
  names and check each against what the new source says about them now.*
- **A reader split across parallel agents must write to disk as it goes.**
  Batch 5 of the Article 10 reports ran as twelve readers at once; five hit a
  rate limit mid-run. Every one had already written its findings file (most
  through a small generator script), so the restart only had to check quotes
  and write notes, not re-read 300 pages. *Have each reader write one file per
  report as soon as the report is read, and have a checker — not the
  reader — verify `raw.text` against the corpus before assembly: the checkers
  found curly-quote mismatches, spliced quotes and a locator carrying a
  report-day owner's first name.*
- **A note for the publisher is not a `conflict`.** Editorial agents asked to
  record disagreements wrote them into `conflict` in their own voice — "the
  page's building.architect is…, this report credits…" — and `conflict` is
  what the publish step writes into a page's `unknowns`. *A `conflict` is a
  sentence a reader of the page sees: the two claims, no source named ("Dated
  both 1924 and 1930"). A correction the page needs is a page edit, made by
  hand, and a note about it goes in the PR.*
- **Parallel readers need a directory each, not a shared scratchpad.** Batch 6 of
  the Article 10 reports ran nine readers at once, and three of them lost helper
  scripts to another reader's file of the same name (`mk.py`, `chk.py`) in the
  common scratchpad, then redid the work in private subfolders. Nothing was lost
  because each wrote its notes file as soon as a report was read. *Give every
  reader its own working directory in the brief, and keep the shared one for the
  orchestrator's scripts.* It happened again with a WORK directory in the
  brief (Edwards 1917, twelve readers): a subagent's own system prompt tells
  it to use the session scratchpad, so readers saved helpers there, one ran
  another's, and 30 lines landed in the wrong reader's output file. *Say in
  the brief that the session scratchpad is off limits, and check after the
  readers finish that every leaf's lines are in exactly one output file and
  inside that reader's range.* (2026-12-18)
- **A place page rejects keys an address page takes.** `city_landmark` and
  `notable_residents` are not in `seed_pages.PLACE_KEYS`, so a publish script that
  writes them onto a park's `place.json` fails `validate.py`. *Route by file: on a
  place page the designation is a timeline entry and a past resident is a dated
  entry about the building's use.*

- **Parallel readers share one rate limit, so they stop together.** The 1910
  contract lists ran as twelve readers and all twelve hit the session limit at
  about 40% of their shards, within a minute of each other. Because each wrote
  its entries and then a `{"_block": i}` marker after every block, the restart
  was mechanical: drop any lines after a reader's last marker, then resume each
  reader with its context ("intact through block N, continue from N+1") rather
  than re-briefing a fresh one. *Have readers mark each unit as done, not just
  write it, so a stop leaves a clean boundary.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A shape regex widened for dirty OCR finds the ads too; filter on the
  column, then rescue on the heading.** 1910's OCR breaks "with" (`wita`,
  `wlta`, `irtth`), and the widened entry shape matched 876 rooming-house ads.
  Requiring two "line of" / "corner of" phrases in a block — the deeds column
  above every list always has them — removed the ads and also short real lists
  under a heading, so heading blocks carrying the entry shape were put back (43).
  *Sample what a filter drops before trusting it, and count both directions.*
- **An earlier batch's unresolved entries have no `street_name`.** A dedupe of
  the 1910 daily lists against the four earlier 1910 batches of the same source
  keyed on `street_name` and offset matched nothing; matched on the address
  text, it found 45 entries that were the same printing. *Match prior batches
  on `address_as_written` and `raw`, never on parsed fields only resolved
  entries carry.*
- **A period street type is not EAS's, and `corner.py` must know every type.**
  The contracts print "Geary street" west of Van Ness, where EAS has only
  `GEARY BLVD`; Birch avenue is `BIRCH ST`; `CLINTON PARK` failed until `PARK`
  joined `corner.py`'s type set. *Map names onto EAS's own list of street
  names and types before batching, and retry a corner that "does not meet" with
  the type dropped.*
- **An EAS address can carry a letter (`1526 A MASONIC AVE`).** Splitting
  "number name type" on it took `A MASONIC` as the street, and the path lookup
  failed. *Pick the plain-numbered address on the parcel; fall back to the
  lettered one only when there is no other.*
- **A 1910 number does not trip the renumbering guard, so a rebuilt parcel gets
  through.** "Alterations to 2200 Post" joined cleanly to a parcel the roll
  dates 1948. *For a printed number, read the record's scope against the roll
  year by hand: an alteration needs a building standing by the record's date,
  a new building a roll year near it; otherwise mark it `unresolved` with
  `by_hand`.*
- **1909's OCR reads a capital N as X, and "X street" is a street.** "X line
  of" is the north line, but in the Sunset "X street" is N street — Noriega —
  and eight entries were first read as Moraga (M). 1909 is also the year the
  lettered streets were renamed, so a list prints both forms in the same week.
  *Read a letter street against the 1909 key (A Anza … W Wawona) and check the
  OCR's X against the street grid before mapping it.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **An alteration cannot pass a year filter built for new work.** `corner.py`'s
  offset-only and corner-only modes keep only parcels whose roll year is within
  two of the record's, so a 1909 alteration to a building of 1900 was dropped
  before the placement rule ever saw it. `corner.py` now takes `built_by`.
  *Give every alteration `built_by` (the year before the record), never
  `year`.* ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A long `corner.py --batch` run outlives a background timeout.** 995 lines in
  one run were killed at ten minutes with nothing written. *Split a batch into
  chunks of about 350 lines and run them in parallel, each to its own output.*
- **A measurement survives a renumbering; a number does not.** The year left
  for last because of the 1909 renumbering printed a line and an offset, or a
  corner, for all but 17 of 1,253 entries, and the offset from a crossing is
  the same before and after. *Before deferring a pre-renumbering source, count
  how many of its records print a number at all.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **The order of a lot's dimensions follows the compass, not frontage first.**
  "W 75 by S 46" on a north-line lot is frontage 75, depth 46, but "S 46 by W
  75" on a corner gives the depth first. A frontage check that took the first
  figure as the frontage refused a correct match. *Apply a frontage test only
  where a dimension is illegible, and read the frontage off the direction that
  runs along the named street.*
- **A quote that starts clean can end on a private name.** The 1908 quotes
  start at "with", which keeps the owner out — but an entry whose amount the
  OCR garbled, cut at the next entry's "with", carries that next entry's owner
  at its tail ("…by W 60; Mary A. McCarthy"). 126 of 2,204 needed a hand cut.
  *End a list entry's quote at the first separator after its location that a
  figure follows, else at the first ";" after the location, and scan every
  quote's tail for a capitalised name before it is written.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A list whose OCR loses both its heading and its amounts is invisible to a
  locator keyed on either.** Five 1908 days' lists were missed until a third
  shape was added: "with" followed by a dash and a work word ("— To erect").
  And an entry that lost its own "with" falls into the gap before the next
  one. *Locate on three shapes, and scan the gaps between cut segments for
  "line of", "corner" and "$" before calling a block read.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **Group by parcel before choosing one entry per building.** A corner lot
  came back on two streets (175 Post and 60 Maiden Lane), so grouping the
  1908 placements by path published two entries for one building and
  `check.py` refused the file. *Group a batch's resolutions by APN, give the
  group the page the parcel already has, then pick its one entry.*
- **A condominium-mapped parcel's point is on its address, not its parcel.**
  Fourteen 1908 parcels the resolver took whole (`sole_parcel_for_address`)
  have every EAS row filed under unit parcels, so `manifest` found no row on
  the parcel with a point and wrote an entry with no `lat` or `zip`;
  `seed-list` died after seeding 45 pages. `manifest` now falls back to the
  EAS row at the resolution's `eas_address`. *A seeder crash mid-list leaves
  the pages it wrote; regenerate the manifest (it skips pages on disk) and
  run it again rather than starting over.*
- **A corner record with a lot it prints but cannot be measured is not a
  corner-only record.** Five 1907 entries for the Phelan building gave "SW
  corner of O'Farrell and Grant" with the flatiron's irregular lot ("W
  295:11 … NE 325:9"), and `corner.py`'s corner-only mode, fed no lot, put
  them on the one corner lot whose roll year fitted: the Kohler & Chase
  building next door, ten storeys to the Phelan's eleven. *Use corner-only
  only where the record prints no lot at all; where it prints one that can't
  be measured (irregular, a figure lost), require the storeys to agree
  exactly, and put a named building on its page by name.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **An amount the OCR garbled can have no figure in it at all.** "sss,ooo",
  "fIO.OOO", "$4ROO": a quote ended at the first figure after the location
  ran on through the next entry's owner, and a quote with no figure after its
  location has nothing to end on. *Trim a quote after its last figure when
  what follows reads as a name, read every quote's tail, and end the rest by
  hand.* In 1907 45 quotes were ended or started by hand.
- **An entry whose "with" the OCR mangled is inside the quote before it.**
  "vtfth", "wia", "-rlth", "wi-th": 50 of 1907's entries ran on inside the
  segment before them, and a quote ended at "the entry's amount" took the
  hidden entry's owner with it. *Find each run-on entry first, by its
  contractor's surname and the nearest with-like token before it, end the
  first quote there, and start the run-on entry's quote at its own "with".*
- **An earlier batch's named-building placement is a lead, not a source.**
  The 1908 batch put "Union Trust building, NE corner of Post and Montgomery"
  on 1 Montgomery Street, whose page records the First National Bank building
  going up on the old Masonic Temple's lot. *Before you reuse a name
  placement, read the page's own record for the name; where it isn't there,
  leave the entry unresolved and say why.*
- **corner.py's crossing estimate can put a parcel in the wrong quadrant, not
  just the wrong distance.** Downtown, where EAS points crowd one side of a
  street, the estimated crossing sits far enough off that `corner.py`'s
  quadrant and side tests passed 576 Sacramento as the SE corner of
  Montgomery and Sacramento, though it is on the north side of Sacramento, and
  600 Eddy as a corner it does not touch. *Re-test every placement against
  each street's own centreline. Fit the centreline from that street's EAS
  points, then centre it between the median offsets of its two sides (a
  plain mean is pulled toward the busier side). A corner needs an outline
  within 65 ft of both centrelines, or EAS addresses on both streets. Where
  the two tests disagree, leave it unresolved.* In 1906 23 placements were
  refused this way. ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A lot that measures and does not match is a refusal, not a corner-only
  record.** Letting a corner record whose printed lot fitted no parcel fall
  through to corner-only mode placed it on whichever corner lot had a fitting
  roll year, a building the lot had just ruled out. *Corner-only is for a
  record that prints no lot. A lot that can be measured and matches nothing
  means the lot was re-cut or the building replaced.*
- **A contract let before 18 April 1906 in the district that burned names a
  building that burned.** The roll's year near 1906 on that lot is the
  replacement, so a geometric fit there is a coincidence of dates. *Never place
  a pre-fire contract in the burned district by geometry. Place it only by
  name, on a building a source says survived (the Sentinel Building's steel
  frame did).*
- **A source retired for one column can be worth a run for another.** The
  Edwards Abstract was struck off in August 2026 after a sample of its deeds:
  metes and bounds, private parties, unusable OCR. All true, and the same
  sheet prints every building contract filed that day, about 110 a month, in
  months the newspapers printed none. *Before retiring a serial, list every
  heading it prints, not only the one the sample landed on; and when the OCR
  cannot be read, use it only to find where to cut the page image.*
  ([sources/edwards-abstract.md](sources/edwards-abstract.md))
- **A batch filed "years not mapped" is not a batch you have ruled out.** The
  1913 read concluded that January, March to mid-July and most of December 1913
  "are in no batch on the bulk route… all 79 `curiv_` batch listings were
  checked" — but `curiv_elderwood_ver02` sat in the dossier's table under
  1900–1905 with "listings only; years not mapped", and its reel folders hold
  16 December 1912 to 15 July 1913: 196 issues the project had written off.
  *Map a batch by listing its reel folders (`data/batches/<batch>/data/<lccn>/`,
  whose names are issue dates) before any sentence that says a year is
  unavailable. One `curl` per reel, a minute for a batch.*
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **Re-anchor a reader's quote on the source text; don't trust it verbatim.**
  Ten readers on one spec returned 48 of 731 quotes that were not in the block
  they came from — a digit transposed, a word dropped, line breaks rejoined
  their own way. Matching each quote's first 20 and last 14 alphanumeric
  characters back into the block and taking the span between them repaired 692
  and confirmed the rest, in seconds. *A quote is evidence, so verify it
  mechanically against the corpus before the findings file is written — and
  treat the ones that will not anchor (a quote spliced across two blocks) as
  the short list to read by hand.*
- **A reader's working notes are not publishable material.** The notes that
  explain a garbled amount or an inferred join also record what the reader
  decided about the owner, and some name the private person they correctly
  kept out of `raw` and `extra`. They were useful to assemble the batch and
  were dropped before it was committed. *Keep reader commentary in the
  scratchpad; carry only the fields the schema asks for into
  `findings/`, and never bulk-copy a note field into a finding.*
- **A page's `cross_streets` is composed, not copied.** Writing the finding's
  `address_as_written` into the timeline entry put raw OCR on 88 pages ("R
  line of .Tone* nfreet. 75 S of ('Tie«tnnt"). *Build the line a reader sees
  from the parsed fields — side, street, offset in feet, cross street — and
  include the lot only where it parses as two dimensions; `address_as_written`
  exists to preserve the source's words in the findings file, which is exactly
  why it cannot go on a page.*
- **A street's centreline is found by number parity, not by the sign of the
  offset.** The 1906 run's centreline test split a street's EAS points into
  two sides by which side of the estimated crossing they fell on; downtown the
  crossing estimate itself sits across the street (at Montgomery and
  Sacramento, every nearby Sacramento point came out on one side), so the
  "centre" was one kerb and the test passed what it was built to refuse.
  *Split the points by even and odd house number — that is what the two sides
  of a street are — and centre the line between the two medians.* The test now
  lives in `corner.py --json` as `centreline_ok`, instead of being rebuilt in
  each run's session script.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A test added mid-module does not reach what was published before it.**
  The centreline test was written during the 1906 run; the 1907–1913
  building-contract batches had been placed and published without it, and
  nobody re-ran it on them. Re-run on the 1908 batch (2026-11-03), it found 25
  published facts on the wrong lot — among them the Union Trust contract on
  1 Montgomery, and three different "corners" of Sutter and Grant all filed on
  block 0294, which fills only one quadrant. *When a check is added, run it
  over every batch already published; `corner.py --retest <findings-file>`
  does it for corner placements.*
- **The EAS-fitted centreline is wrong in two ways the street network isn't.**
  Centring a street between its even and odd medians fails where both
  parities sit on one side (Lincoln Way along the park), and it passed 1450
  Leavenworth, 1510 Shrader and 306 Fell as the "W line" and "S line" when each
  is on the other side, which the DPW segments' left/right address ranges
  confirm. *Test against the DPW street centrelines (`3psu-pn9h`): they give the
  real intersection node and each block's odd and even side, with no
  dependence on where addresses happen to be. `--retest` does; `--batch` still
  uses the EAS fit and should move to the network next.* And a fixed reach
  from the node misjudges very wide streets: the Claus Spreckels Building's
  exact 75 by 70 lot is 125 ft from Market and Third's node and is the corner.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A street network's first vertex is not the street's direction.** DPW
  centreline segments often begin with a 25–60 ft kerb-return arc, so
  `--retest` took Market at 7th as running 13° north of east and Broadway at
  Mason as running north, and flagged three correct placements as on the
  wrong side. *Take a bearing from the first vertex at least 100 ft from the
  node, or the far end.* And a retest's disagreement names a lot, not a
  verdict: of 1907's 18, 3 were the axis, 1 a wide-street reach, and 3 had the
  right parcel one corner over, which earned a re-placement rather than only
  a retraction. ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **An exact lot area is evidence of a lot only where the lots differ.** The
  1909 batch put a "NE corner of Washington and Locust, 50 by 127:8½" contract
  on 3560 Washington because its area matched to the square foot — but every
  full-depth lot on that block face is 127:8½ deep and most are 50 wide, and
  3560 is three lots from the corner. On a tract of uniform lots the area says
  nothing about position; the corner or the offset has to. *Before taking an
  area match, count how many lots on the block face share it.* A cheaper
  check catches the wrong-quadrant half: **a corner parcel's own number says
  which side of the cross street it is on** (500 Guerrero is in the block south
  of 17th, so it cannot be the NW corner), and its parity which side of its own
  street. ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A retraction has to reach the copy another batch published.** The
  same printing is often read twice — the daily list and the Saturday
  section, a contracts pass and a permits re-read — and the second copy is
  declined as "already on the page". In 1910 the re-test flagged 19th and
  Mission's contract on 2280 Mission in the contracts batch, where it was
  declined; the fact on the page came from `sn85066387-1910-permits-0138`,
  which the re-test never reads. *When a flagged entry is declined as a
  duplicate, the published twin is the one to retract.* `corner.py --retest`
  now prints each disagreement's twins (same date, same parcel, any sibling
  file); check them before closing. The same re-test found the lot-area trap
  twice more — 415 O'Farrell and 2280 Mission each matched the record's area
  within 2% and sat 75-85 ft from the corner it names.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A check that tests nothing reports nothing wrong.** `corner.py --retest`
  on the 1910 January–June real-estate batch printed "41 placements: 41
  untested" with exit 0: the batch's hand placements kept their corners only
  in `address_as_written`, and the test reads structured fields. Seven more
  published batches (the 1910 h2/permits/offsets files and the 1911–1913
  contract lists, about 530 placements) carry none either. *Read the counts,
  not the exit code, and make a placement's geometry machine-readable when it
  is written* — `--retest` now names the gap as `no fields`.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A line's offset is checkable; a multi-street node is not where it is
  measured from.** `--retest` tested a line entry for its side of the street
  only. It now also checks that the parcel's frontage overlaps the record's
  lot: the node is the centreline crossing, so the frontage should begin half
  a cross street's width past the printed offset — 22-39 ft on every 1910
  real-estate offset entry. Records with two streets and no quadrant now get
  the 100 ft reach test. *Where several streets meet in one DPW node on
  Market (Third–Kearny–Geary; Grant–O'Farrell) the node sits about 100 ft off
  the cross street's line, and a flag there is a re-read, not a verdict:*
  701 Market's exact 75 ft Claus Spreckels lot puts 711 at 75 ft, as printed.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A lot area matched to the wrong piece of the record is no match.** The
  1910 July–December batch put "south side of Market, 250 feet west of Sixth,
  with an L 25x90 in Stevenson" on 1023 Market because the parcel is 2,250
  sq ft — the L's size, not the Market lot's, which the record never gives —
  and the re-test found its frontage 30-60 ft short of the printed offset.
  *Match an area only against the lot the record dimensions, and only where
  that lot is the building's.* And when re-testing an offset, **measure from
  the block's first lot, not from half a street past the node**: at 7th
  Avenue and California the block begins 74 ft from the DPW node.
  `corner.py A B --along DIR` prints every outline's span from the node, so
  the block line and the lot at the printed offset can be read off directly.
  ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **An offset has two block faces, and the finding can record the wrong one.**
  "NW line of Madrid, 125 NE of Persia" was placed on 523 Madrid, whose own
  `cross_street` read "PERSIA (block face to RUSSIA)" — the face SW of Persia,
  on the opposite side: diagonally across the intersection, with a lot of the
  right size at the right offset, because every lot there is 25 by 100.
  *Check the block face against the record's direction before measuring
  along it, and the number's parity against its side;* `--retest` caught it
  only once the record's side was written down as a field. And a note that
  calls a placement "the one corner parcel" is a claim to measure: 4117 18th
  was three lots in. (1910 permits re-test, 2026-11-10;
  [sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A bulk crawl of a walled host costs the one route that was open.** Mapping
  Chronicling America's reel folders one listing each (about 900 requests in
  a few minutes) drew a host-wide Cloudflare challenge, and the tarball
  download that followed saved a 5.6 KB challenge page under the `.tar.bz2`
  name and kept doing so for 45 minutes. *Find a gap from the cheapest
  listing that answers it — reel names sort in issue order across batches, so
  one listing per batch shows which reel sits next to the gap — pace anything
  more at seconds per request, and check a download with `file` before
  trusting it.* ([sources/loc-newspapers.md](sources/loc-newspapers.md))
- **A reader will do arithmetic to supply what the page does not state.** One
  of eight readers on the 1970 Planning Commission minutes turned a speaker's
  "built 112 years ago" into a finding dated "about 1858", and two more
  "corrected" a resolution number from the run of numbers around it. Each one
  is reasonable and each one is a fact the source never printed, and the
  first would have put an extrapolated year on a landmark's page beside the
  National Register's own. *Write into the reader spec that a date or number
  is what the page prints, and that working one out — from an age, a
  sequence, a neighbouring entry — goes in `reader_note`, never in `date` or
  `extra`.*
- **An action reported without its own date is dated "by" the report, not
  at it.** The 1971 Planning Commission minutes report seven Board of
  Supervisors actions as "at its meeting on Monday", and three of ten readers,
  told not to work out a date, dated each one to the Commission meeting that
  reported it instead — a day the Board never sat, which would have put a
  landmark's Board vote on the wrong date beside the Article 10 report's own.
  *Write into the reader spec what to do when the date is missing, not only
  what not to compute: the entry takes the reporting meeting's date and says
  "By 26 August 1971, the Board of Supervisors had approved…", which is true
  as written.* ([sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **The Internet Archive's hOCR page index has a span for every leaf, the
  colour cards included.** `_hocr_pageindex.json` lists one span per
  `scandata.xml` leaf, so the card at leaf 0 has a span (empty) and every
  real page's span index runs one ahead of the viewer's `page/n<i>`. Dropping
  the cards' files after splitting by span index does not fix it; the viewer
  number has to be counted among the leaves not marked
  `addToAccessFormats=false`. *Before splitting any Internet Archive scan,
  confirm the mapping by finding one known quote on the viewer page a
  citation names.*
  **Each span is four numbers, and the text offsets are the first two.**
  `_hocr_pageindex.json` rows read `[text_start, text_end, html_start,
  html_end]` — the first pair indexes `_hocr_searchtext.txt`, the second the
  hOCR HTML. Slicing the search text with the last two gave volume 41 of the
  Planning Commission minutes 22 pages of text and 328 empty ones, which
  looks like a mostly blank scan rather than a wrong index. *If a split
  leaves most leaves empty, check which pair of offsets you used before
  believing the scan.*
- **A word-count floor for "this page has text" drops the short pages that
  carry the votes.** Splitting volume 34 of the Planning Commission minutes,
  a filter keeping pages with 40 or more four-letter words skipped six pages
  that close a meeting — a resolution number, a roll call, two lines of
  motion — so six decisions had no page to be read from. Keeping any page
  that also prints a meeting header ("MINUTES OF THE") brought them back.
  The header test is a second trap of the same kind: volume 39 (1980) heads
  its pages "SUMMARY OF THE" and "SUMMARIES OF THE", and the OCR prints the
  words with two spaces between them, so a literal `"MINUTES OF THE" in text`
  kept none of the five short vote pages it was written for. Match the
  volume's own header words with `\s+` between them.
  *Before trusting a text-page filter, list the pages it drops and read a
  handful; a short page is often the end of something, not nothing.*
  ([sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A line filter drops whatever shares the line.** Reading volume 40 (1994)
  of the Planning Commission minutes with the speaker lists grepped out
  (`^SPEAKERS`, `^(Pro`, `^(Con`) to save context, 25 pages in, the OCR had
  run "(Con): …, neighbor ACTION: Approved as drafted VOTE: +6 -0
  RESOLUTION No. 13621" onto one line, so the filter had removed the
  decisions it was meant to keep in view; one item's outcome was missing
  outright. *Strip only whole boilerplate paragraphs that never carry a fact
  (notice of appeals, accessibility policy), and before relying on any line
  filter grep what it drops for the words you are reading for.*
  ([sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A record with a block and lot and no street number is unresolved by the
  tool and placeable by hand.** `resolve_eas.py` reads
  `assessor_block_as_recorded` only to choose among parcels an address already
  found, so a planning case located as "Lot 15, Block 4209, north side of 24th
  Street west of York Street" came back "nothing to look up" — 72 of the 1970
  minutes' unresolved findings printed their own lot. Looking each lot up in
  `acdm-wktn` and EAS by `parcel_number` placed 33 of them; the rest named
  several lots, or a lot with no address. The tool now says this in the note
  rather than "it cannot become a page". *Grep a batch's unresolved entries
  for a recorded lot before closing it, and check whether the parcel is a
  Rec and Park place before seeding it.*
- **A clean EAS join can land on a condominium's original lot, and the
  seeder then skips it without a word of warning.** EAS keeps a condominium
  tower's street number on the lot the building stood on before it was
  mapped, and that lot is still active in `sf-parcels`; the assessor moved
  the building onto unit lots of the same block (`0071C301`…). The join
  resolves, `manifest` lists the parcel, and `seed-list` prints "no 2025 roll
  row … skipped" — five Russian Hill towers in the 1972 Planning Commission
  minutes went that way, and the facts had no page to land on. `resolve_eas.py
  report` now lists every resolution onto a parcel with no roll row. *Read
  that list before `manifest`, check the roll for `<block>C…` parcels at the
  address, and write the building with `seed_pages.py condo <page> --lots …`
  (#228, #446).*
  ([sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A condominium's units share a map lot; a coin toss does not.** Since
  #228 a condominium building has a page, so the resolver stopped deferring
  an address whose point falls on many unit parcels (#446). The test that
  tells one building's units from parcels that merely meet at a point is
  `mapblklot`: 988 Market Street's twenty parcels all carry `0342018`, and
  nineteen are office condominiums. The roll's class alone would not do —
  the stack's retail lot is "Office with Major Retail Units". 701 Illinois
  Street's two parcels are a Port seawall lot and Pier 70's 21-acre lot, no
  map in common, and stay unresolved. *Where one parcel on the point already
  has a page, that one wins: 801 Market Street's four airspace lots.*
- **A designation's printed number can put it on the building next door,
  and nothing in the tool will say so.** Two 1973 landmark votes resolved
  cleanly onto the wrong parcel: the Haslett Warehouse's case header prints
  600 Beach Street, which EAS joins to the Cannery beside it (its resolution
  prints 680), and the Lilienthal-Orville Pratt House's "1820 California" is
  filed in EAS on both the landmark's parcel and its neighbour's, and the join
  took the neighbour. Both looked like ordinary EAS exact matches. *For any
  finding that names a building, check the resolved page against the page
  that already names it (`check.py --overlap` lists those "by name"); where
  they differ, the named building decides the parcel.*
  ([sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A reader stopped by a usage limit can be resumed, not re-run.** Five of
  thirteen parallel readers on the 1973–74 minutes hit a session limit part-way;
  sending each a message to continue resumed it from its own transcript, and
  all five finished their pages without re-reading. *Check the output file
  for a `_summary` line before trusting a reader is done; a file without one
  is a reader that stopped.*
- **When EAS has no record of a number, the assessor's roll may still carry
  it.** The roll's `property_location` keeps a parcel's range as the city once
  filed it: the 1976 minutes' "5505 Geary Boulevard" is in no EAS row, but
  the 2025 roll files parcel 1525001 as `5505 5501 GEARY`, and its 3,600 sq ft
  lot is exactly the 36 x 100 ft corner the record measures. The resolver
  calls such a number dead and offers neighbours. *Where the record gives a
  lot size, look the street's neighbouring parcels up on the roll and read
  `property_location`; a range that contains the dead number, on a lot of the
  record's area, places it by hand.* The same run used the record's lot area
  the other way, to refuse an exact EAS join: 1650 Webster joins a 16,246 sq
  ft lot whose building the roll dates 1974, where the record measured a
  19,011 sq ft parking lot still open in 1976.
  ([sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
  Where the record gives no lot size, a named building is the other check:
  the Forbidden City's 363 Sutter is in no EAS row, the roll files parcel
  0294017 as `0369 0355 SUTTER`, and Planning's historic-resource record for
  that parcel is titled "FORBIDDEN CITY NIGHT CLUB" — range and name agree,
  so it was placed by hand. (2026-11-15, east-west-journal)
- **DataSF's `data.sfgov.org` now answers with an HTML redirect to
  `data.sf.gov`.** The repo's tools follow it, but an ad hoc `curl` without
  `-L` gets a meta-refresh page and a JSON parser fails on it, which reads
  like an empty or broken dataset. *Use `curl -L`, or query `data.sf.gov`
  directly.* (2026-10-15)
- **A quote read from concatenated pages can cross a page break.** Reading a
  scan in chunks of several OCR pages let twelve of 169 `raw_text` spans run
  from one page onto the next, so they matched no single cited page. *Re-match
  every quote to the one page it cites before writing the file — a
  whitespace-flexible search of the page text — and trim or re-cite any that
  straddle.* (2026-10-17,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A condominium's unit parcel can pass as the building when the roll files
  it under unit `0000`.** `resolve_eas.py` let a condominium-class parcel
  through as a building whenever EAS held the recorded number on that one
  parcel and the roll's `property_location` named no unit. Two 1978
  conversions slipped through that way: 1097 Green's unit parcel is filed as
  `1896 LEAVENWORTH ST0000`, the building's other frontage, and 439
  Greenwich's as `0439 GREENWICH ST0000` — and the site already had a page on
  the first. Both have a lot area of zero, which no whole building has. The
  resolver now defers a condominium-class parcel with zero lot area whatever
  its unit suffix. *On a batch of condominium conversions, read the roll's
  `lot_area` and class for every join, not only the ones the tool flags.*
  (2026-10-18,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A record that prints two lots has no single lot to put in the lot field.**
  `resolve_eas.py` reads `assessor_lot_as_recorded` as the record's own choice
  of parcel and uses it to pick one parcel out of a recorded range ("the
  record names assessor block 1802 lot 011 itself, which is 1802011, so that
  is the parcel taken"). A 1978 rezoning of "1373-79 47th Avenue … Lots 10A
  and 11" came back resolved on lot 11 because the reader had copied the
  second lot into the field — a choice the record never made, and the two
  lots are two parcels today. *Where a record prints several lots, put only
  the block in `assessor_block_as_recorded`, list the lots in
  `extra.assessor_lots_as_recorded`, and leave `assessor_lot_as_recorded`
  empty unless one lot is the building the fact is about.* (2026-10-19,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **The roll's commercial condominium classes say "Condo", not
  "Condominium".** `resolve_eas.py` tested the class for the whole word, so
  1545 Broadway (the 1979 minutes) joined cleanly to a parcel the roll
  classes "Commercial Store Condo" — unit `0001A`, zero lot area — and the
  manifest listed it for seeding. The test now matches "condo". *Before
  seeding, list the manifest's parcels with the roll's class, unit suffix
  and lot area; a zero area or a unit suffix is a unit, whatever the class
  says.* (2026-10-20,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A quote of a vote is where a name slips into a findings file.** The
  minutes print every decision as "moved by Commissioner A, seconded by
  Commissioner B and passed …", and a reader choosing the shortest span that
  proves the vote takes the whole sentence: 23 of the 1979 batch's 163
  `raw_text` spans named a commissioner, and 15 more had passed unnoticed in
  five earlier batches, against a reader spec that bars every personal name.
  *Quote from "passed" or "carried". `check.py` now fails a minutes quote
  that names a commissioner; for any source whose spec bars names, grep the
  quotes, not only the descriptions, before writing the file.* (2026-10-20,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **EAS spells some streets its own way, and one was renamed outright.** The
  1996 minutes' FORESTER, POWHATAN and PHELAN came back "not a street in the
  city's address register": EAS has FOERSTER ST and POWHATTAN AVE, and Phelan
  Avenue has been Frida Kahlo Way since 2018. `--alias FORESTER=FOERSTER
  --alias POWHATAN=POWHATTAN --alias "PHELAN=FRIDA KAHLO"` placed the first two;
  the third still has no number EAS holds. *When `report` prints "no EAS street
  for", try the city's spelling and the street's current name before calling
  the finding unplaceable.* (2026-10-26,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **`--area-from-nhood` is all or nothing, and some of its directories do not
  exist.** On the 1996 minutes it fixed Mission Street addresses the
  nearest-page rule had filed under `mission` (4523 is the Excelsior, 4300 and
  5226 the Outer Mission), but in the same pass it moved twenty more onto
  `financial-district-south-beach`, `castro-upper-market` and `twin-peaks`,
  which the site does not use. *Run `apply` without it, diff a second run
  with it, and carry over by hand (`by_hand`, the reason in `method`) only the
  directories the site already files pages under.* (2026-10-26)
- **A survey's district records and its context statement are one document
  twice.** The South of Market context statement reprints the architect lists
  and biographies of the survey's DPR 523D district records almost word for
  word, and it reached the pages first; 57 of the district records' 190
  resolved findings were already there. What the records add is what the
  statement compressed out — builders, developers, business occupants by
  year, the names of lodginghouses. *Before reading a district record, peek
  the context statement that cites it; expect its lists to be duplicates and
  read for the rest.* (2026-10-25,
  [sources/sf-context-statements.md](sources/sf-context-statements.md))
- **Seeding a page for a fact about a building the roll says is gone makes a
  page to delete.** The replacement-building scan in `check.py --overlap` read
  the roll year off the page, so it was blind to every page a batch had yet to
  seed, and a run seeded three pages whose only fact was a credit for the
  building before (rolls of 1993, 1995, 2018). The scan now reads the year out
  of the resolver's `method` for unseeded paths and marks them
  `(not seeded yet)`. *Run `--overlap` before `manifest`, not only after
  `seed-list`.* (2026-10-25,
  [sources/sf-context-statements.md](sources/sf-context-statements.md))
- **A one-sided bound is a date; "at an unknown date" is not.** Survey
  construction histories mostly say "before 1975", "after 1982" or "1950s or
  later" rather than a year. Take the bound as the entry's `date` — the
  renderer's `date_key` sorts "before 1975" ahead of 1975 and "after 1982" at
  1982 — and keep the phrase out of the description, or the rail says the date
  twice. A clause dated "at an unknown date" or "recently" stays `unresolved`
  even on a resolved building. *And `--overlap` run after the pages are written
  scores the batch's own entries as duplicates whenever the page cites a
  per-document id that is not the register id (`van-ness-auto-row-survey-forms`
  under `sf-context-statements`): 21 false hits in a batch of 38. Run it with
  the page edits stashed (`git stash push -- san-francisco`) to see only what
  was already there.* (2026-10-27,
  [sources/sf-context-statements.md](sources/sf-context-statements.md))
- **EAS can file one number of a street with no type beside typed ones.**
  Sutro Tower is "1 LA AVANZADA" in EAS, with no street type, while its
  parcel's other number is "250 LA AVANZADA ST". The 1997 minutes' "1 La
  Avanzada Street" looked the typed key up, found nothing, and came back "the
  address does not exist today" — for a tower that has stood since 1973.
  `resolve_eas.py` now falls back to the untyped row of the same name and
  number (never to a row of another type). *When a landmark-sized building
  comes back "does not exist", query EAS for the number with `address like`
  before believing it.* (2026-10-28,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **A quote taken from the line that carries the action can start inside the
  speaker list.** Action minutes run "SPEAKERS: …, <name> ACTION: Take D.R.
  Disapproved" onto one OCR line, and a reader quoting "the line with the
  action" carries the last speaker's name into `raw.text`. Reading volume 45
  (1998) of the Planning Commission minutes from a view that collapsed the
  AYES/NOES/ABSENT lists to counts, nine drafted quotes began with a speaker's
  surname or quoted the collapsed vote line, which is not on the page at all.
  *Quote from `ACTION:` onward, or from the request's own clause, and match
  every span mechanically against the raw page file before writing the
  findings file — a reading view is for reading, never for quoting.*
  (2026-10-31,
  [sources/sf-planning-commission-minutes.md](sources/sf-planning-commission-minutes.md))
- **One map lot can hold several buildings, and a point query cut short hides
  the one you want.** 736 Mission Street, the Contemporary Jewish Museum, has
  a parcel of its own, 3706276, which sf-parcels states as 736–736 Mission.
  Its EAS point falls in 154 active parcels of one map lot: the museum, the
  706 Mission tower's units and a garage. `resolve_eas.py` asked each point
  for twenty parcels, got twenty of the tower's units, and since #446 filed
  the museum on unit 0503 of the building next door. The point query is no
  longer truncated, a condominium stack is narrowed to the parcels that state
  the recorded number, and `report` lists any condominium resolution whose
  unit the roll files at another number while EAS lists the recorded number
  nowhere on that map lot. *Read that list before `apply` or `manifest`; a
  parcel whose own range is the recorded address decides it.* (2026-11-09,
  #557)

- **An external reader told "no names" still writes them, and a
  capitalised-word filter can't find them.** Meta Muse's permit-appeals run
  kept private names out of its descriptions but put them in reader notes
  and quotations ("recorded as X dba Y", "Letter from X for the …").
  Flagging every capitalised pair caught O'Farrell, Sansome and Bureau of
  Building Inspection and was useless. What worked: harvest the people the
  source itself prints — after Mr./Mrs./Esq., in the appellant lines, after
  "represented by" — drop any token the source also uses in lower case or in
  a business name, and scrub only those full names (or a harvested first name
  before a harvested surname). Then drop any note sentence that lost a name.
  *Run it over every field that is committed, not only the description.*
  (2026-11-10, sf-board-of-permit-appeals-minutes)

- **Minutes printed in two columns lose their votes in the OCR.** From
  October 1980 the Board of Permit Appeals typed each appeal on the left and
  its vote in an ACTION column on the right; the hOCR search text strings the
  appeals together and dumps the votes in a heap after them, sometimes split
  across items, so pairing by order guesses wrong wherever an appeal has no
  vote or two lines of one. Fetch the page image
  (`https://archive.org/download/<item>/page/n<N>_w1100.jpg`) for every page
  with an ACTION column and pair each vote by eye; it cost sixteen images for
  a 60-page volume and is the only reading that holds. A permit protest that
  the Board *upholds* leaves the permit standing; an appeal against a
  *denial* that it upholds keeps the denial — write the description from
  the decision appealed, not the verb. (2026-11-11,
  sf-board-of-permit-appeals-minutes)
- **A record that gives a lot can be placed without asking the roll what year
  the building is.** 10,495 Call entries sat unresolved because `corner.py`
  accepts a parcel only when its roll year fits, and because it lists only
  blocks with an EAS point within 60 m, so a block that is one large parcel is
  invisible to it. Drawing the record's own lot as a rectangle on the
  `acdm-wktn` shapes, in a frame along the street's DPW heading with its
  origin at the block's first lot lines, placed about 2,800 of them; against
  the placements already published and re-tested it agreed on 876 of 884
  where the lot is unchanged. *Place by geometry first, then ask separately
  whether the building described is the one standing.* Where every parcel
  under the lot is later, the fact is `site history` on that parcel's page,
  worded so it cannot be read as today's building. (2026-11-12; engine in the
  project files under `pre1909/`, to be moved into `research/tools/`;
  [sources/loc-newspapers.md](sources/loc-newspapers.md))
- **Only a lot whose lines fall on today's lot lines is safe to take from the
  geometry alone.** A 120-row break test found no wrong parcel among 45 rows
  where one parcel is the record's lot, and 4 among 75 where the lot printed
  no size or sat inside a merged parcel: a block corner moved 64 ft by
  Octavia Boulevard, a "SE corner" whose lot ran "E 110 by N 23", Ivy read
  for Lily, 185 for 165. Broadway was widened about 7 ft a side after 1909.
  *Use the lot's compass letters as a check on the corner named, compare the
  block corner either side of the cross street, and treat a record with no
  lot as a point, not a placement.* (2026-11-12)
- **The roll year cannot say whether a building was replaced.** In review
  the roll called standing buildings later (a remodel year on the Hotel
  Drake-Wiltshire, a condominium-conversion year on the Chronicle Building),
  called the 1912 Flood mansion earlier, and kept 1907 on a cleared lot.
  114 of 283 exact-lot rows were held on this alone. *Publish a contract as
  a fact about the standing building only where storeys agree and the year
  fits, or the page documents the building from another source; publish it
  as site history only where a specific year 15 or more years later comes
  with different storeys or use, or a documented successor.* A contract for
  a low building followed by one for "alterations and additions" on the same
  lot is often how a taller building came about (3040 16th, 414 9th, 128
  Eddy). (2026-11-12)
- **A finding's `raw.text` is a clip, not the entry.** The extraction cut the
  owner clause before "with" and sometimes the price after the lot, so a
  reviewer given only the clip reports owner firms and prices as "not in the
  print". *Tell a reviewer what was cut, or give them the page text.*
  (2026-11-12)
- **Seed the drafts first, then review, then delete the drafts that earned
  nothing.** For 196 exact-lot contracts on parcels with no page, the draft
  pages gave the second readers what the roll alone could not: the permit
  history (a filed demolition, a 2007 permit raising a cottage two levels, a
  parcel that is now a park) and the survey status. 135 contracts kept 119
  pages; 59 drafts went. The roll counts a raised basement or an attic as a
  storey in about a third of these, so a one-storey gap with the year exact
  is recorded in `unknowns`, not held. `resolve_eas.py` files a new page under
  the nearest published page on the same street, which put 234 Stockton Street
  in `chinatown`; *read the area of every new page before committing.* And
  *a record with no lot is safe only where its starting line is a lot line
  today*: against earlier hand placements that grade agreed 222 times in 222,
  a bare named corner 60 in 69. (2026-11-13)
- **`seed-list` caches its fetches under the manifest's name, so a manifest
  you append to is not fetched again.** Adding 132 parcels to
  `loc-newspapers-lot-geometry.json` and re-running reported "no 2025 roll
  row" for every one and created nothing: the roll, permit and historic
  files in `.cache/` were the first run's. *Move `.cache/*__<manifest>.json`
  aside before re-running a grown manifest.* And expect a lower keep rate
  where the record prints no lot: 45 of 141 against 135 of 196, because with
  no lot size to match the reader has only the roll year and storeys, and a
  description that merges two buildings into one (1028 Clay) or one house
  out of three (2543 Vallejo) is caught only by reading the clip.
  (2026-11-14)
- **An Internet Archive `_djvu.txt` has no page breaks, so it cannot give a
  finding its page.** The East/West run located each finding by searching an
  anchor phrase in `<id>_hocr_searchtext.txt.gz` and mapping the character
  offset through `<id>_hocr_pageindex.json.gz` (one range per zero-based
  leaf), then reading the printed page from `<id>_page_numbers.json`, which is
  blank on most front pages (use leaf + 1 there). Pick an anchor that is a
  proper name rather than an address: the OCR mangles digits, and a number the
  djvu text gives may not match the search text byte for byte. The search
  text also keeps the column's line-end hyphens ("Restau- rant", "Eul- crum")
  that the djvu text has joined, so an anchor that spans a hyphenated word
  finds nothing and the finding loses its page; anchor on a headline or a
  short phrase, and re-run any anchor that comes back unlocated. Check, too,
  that the anchor's first hit is the article you mean: a tong's name on the
  front page matched before its continuation on page 7. (2026-11-13)
- **`address_note_as_recorded` must be a bare address.** The resolver parses
  it as an address, so a sentence put there ("the 1971 issue gives 950
  Stockton") is read as a street name and the finding falls through. Put the
  bare number and street in that key and the explanation in a separate key
  such as `address_note_source`.
- **Newspaper OCR mangles house numbers in repeatable ways.** In East/West a
  leading `6` became `0` or vanished, a `9` was inserted before a `0` or `6`,
  and `½` read as `12`. Group the mentions by street and look for a clean
  print of the same institution in another issue before resolving a number;
  the dossier lists the patterns.
- **A run's extraction script belongs in `research/tools/`, not a scratch
  directory.** The East/West mention extractor was kept outside the repo and
  lost with its container; the next run spent its first hour rebuilding it.
  `research/tools/ocr_mentions.py` is now the newspaper mention pass for any
  djvu-text corpus (`extract <corpus> --items items.tsv --from --to`), and its
  stderr line is the coverage note's counts. (2026-11-14) It happened again in December 2026: the Edwards
  1914 and 1915 runs kept their scripts in `/mnt/project-files/`; the 1915
  pipeline is now committed in `research/tools/edwards/`.
- **Parallel readers over-collect, so re-read every candidate yourself.** Four
  readers given a written brief returned 345 candidates from 646 East/West
  windows; 167 survived. What they took that a finding should not be: a
  venue named in a calendar listing ("X hosted a luncheon") written up as
  occupancy, the bare presence of a shop or bank branch, a restaurant's
  health-permit action, a printed date silently corrected (1960 → 1906), and
  a private death. Put "a venue listing is not occupancy" in the brief, and
  ask for an anchor phrase without digits so the leaf can be found. (2026-11-14)
- **A bare occupancy line is a duplicate when the page already names the
  occupant.** `check.py --overlap` scores "The Guadalupe Church was here" at
  100% against a page that says the church was built in 1912, and it is right
  to: decline it rather than add a weaker line beside a better one. Fifteen of
  the 1979–1981 East/West declines were this. (2026-11-14)
- **An address the directory no longer has is a tracing job with six traps,
  and four in five rows survive it.** Of 782 Planning Commission rows whose
  number is gone from EAS or split across parcels, 511 traced to one parcel,
  194 named several, 77 could not be tied. The chain is: the record's printed
  block and lot, then `sf-parcels` (`acdm-wktn`) including `active=false` rows
  and their `date_map_drop`, then the active parcel under the retired
  centroid, then the roll's `property_location` and DBI permits for the old
  number. The traps, each of which put a row on the wrong parcel at least
  once: (1) **`sf-parcels` does not keep every retired lot**, so "absent"
  is not "never existed"; a permit carrying the old lot is the only bridge.
  (2) **A split lot hides behind the centroid.** The retired lot's centroid
  falls in one successor; the others are found only by the retired shape or
  by `date_map_add` equal to the drop date. (3) **A record that prints two or
  more lots is about all of them**; the resolver now declines to pick one
  (`spans_more`). (4) **Minutes drop block letters and misread blocks**
  ("7031" for 7031A), and the same lot number on the plain block is a
  different parcel; take a printed lot only when its roll or parcel range
  carries a number the record gives. (5) **EAS files live addresses under
  retired lots**, condominiums above all, so a parcel lookup by APN returns
  nothing for a building that stands; go by `mapblklot` and the roll. (6)
  **Street types collide**: a number gone from the Street can still be
  live on the Avenue or Terrace of the same name, so match the type on the
  roll row before taking a permit as a bridge. Two dates also
  mislead: a permit's completed date is often its filed date, and the roll's
  year built can be a conversion or major alteration, so "built after the
  record" is evidence of replacement only with a demolition or new
  construction permit beside it. A roll range such as "0000 to 0099" is a
  catch-all and proves no address. Scripts and per-row verdicts are in the
  project files under `retired-addresses/`. (2026-11-13,
  sf-planning-commission-minutes)
- **A fact about what stood before goes on the page as `site history`, and
  says the present building is later.** 51 rows described a garage, a
  theatre or a vacant lot on a parcel whose building was put up afterwards.
  Each was published as `site history` (or kept as `planning decision`) with
  a closing sentence giving the present building's year, so the row cannot
  be read as a description of today's building. A predecessor fact with no
  page to land on was declined, never used to seed one. (2026-11-13,
  sf-planning-commission-minutes)
- **Check the lots after seeding, and expect a fifth of condominium pages to
  be wrong.** After seeding 129 pages for retired addresses, 24 seeded
  condominium pages had lots that did not equal the active roll parcels of
  the finding's map lot: plain pages on one unit, a run that joined two
  neighbouring condominiums, a run that stopped short. Twenty were corrected
  with `seed_pages.py condo --lots`; four were phases of large complexes
  (339, 346, 152 and 132 units on one map lot) and were removed with their
  rows held. Rows landing on an existing page with the same fault were held,
  not published. (2026-11-13, sf-planning-commission-minutes)
- **Minutes that print no block and lot leave three ties, and geometry alone
  is not one of them.** The Board of Permit Appeals minutes give a street
  number and nothing else, so of 528 rows whose number EAS no longer holds
  only 3 could start from a printed lot. 312 traced to one parcel: 173 by a
  DBI permit filed at the old number that names the lot, 60 by an
  `sf-parcels` or roll address range that contains the number, 25 by EAS
  numbers either side of it on one parcel, 51 by parcel geometry only. The
  geometry-only rows ("the frontage north of 522 is all one lot") were held,
  with 38 more whose trace called its own tie an inference and 14 where two
  readings of the same site disagreed: 205 were written, 184 found no tie
  and 32 name several parcels. A permit is the strongest bridge and still
  needs two checks: the lot it names must sit on the record's side of the
  street (odd and even), and the permit's street type must be the record's,
  since these minutes print "Innes Street" for Innes Avenue and a permit at
  "687 29th" can be the Avenue. Permit data starts in 1981, so a building
  that went before then usually has no bridge at all. (2026-11-13,
  sf-board-of-permit-appeals-minutes)
- **An environmental report describes what was on the site before the
  project, so a recovered address there is usually a predecessor, and the
  finding's sentence cannot go on the page as written.** Of 461 rows whose
  address is gone, 308 traced to one parcel, 115 of those were held (66 on
  geometry alone) and 169 were written; on more than half of them the roll
  dates today's building after the fact. Each published row (91, 53 of them site
  history) was reworded by hand to say "then on this site, at <old
  address>" and closes with the present building's year. Declined at that
  stage: 19 bare survey ratings or list entries, which say only that a
  building was surveyed; 9 rows another document had already told (a site's
  own report and the downtown study repeat each other); 4 names the scan
  garbled ("Erandenstein Bldg"); 3 rows about "the building" on a site that
  held two. A demolished building's rating was dropped, its description
  kept. One trap: the roll gives a merged lot the year of the newest building
  on it (the Williams Building stands on a lot the roll dates 2005, the
  year of the hotel tower beside it), so "replaced" needs a demolition
  permit, not only a later roll year. (2026-11-13,
  sf-environmental-review)
- **A photograph caption is the weakest address there is: two rows in three
  with a retired number found no tie at all.** Of 497 digitalsf rows whose
  number EAS no longer holds, 338 could not be tied to a parcel, 149 traced
  to one and 64 of those were held (45 on geometry alone); 73 were written
  and 41 published. A caption carries no block and lot, most photographs
  predate permit data (1981), and the number in the catalogue's title is
  often not a street number: an engine-company number, a bus line, the tail
  of a fraction ("2062 1/2 Pine St" filed as "2 Pine St"). Read the raw
  caption before tracing the title's number. A photograph of a building
  since replaced is published as "then on this site at <old address>" with
  the present building's year; one with no usable date was declined, since
  nothing shows which building it is. (2026-11-13, digitalsf)
- **A trade weekly's permit listing places a lot by a distance from a corner,
  and that location survives OCR far better than the rest of the entry.** In
  one half-year volume of *Building and Engineering News* the parsed location
  was right on 384 of 385 rows read against the page image; about 160 of the
  same rows needed a cost, a name or the description corrected (a digit
  dropped or added, two entries run together at a column break). Place by
  geometry, then read the image for everything else before publishing, and
  check a contract's total against its payment schedule. (2026-11-14,
  building-engineering-news)
- **The Internet Archive reader's `/page/n<index>` counts displayed pages,
  not scan leaves.** Where scandata marks leaf 0 as deleted, `n144` shows
  `<id>_0145.jp2`, and the zero-based page index of `_djvu.xml` is the reader
  index. Ask `BookReaderJSIA.php` which leaf an index shows before writing
  376 citation links. (2026-11-14, building-engineering-news)
- **Check a seeded batch's directories against the neighborhood each parcel
  is in, after seeding.** The resolver's nearest-page rule filed 44 of 242
  new pages under a neighbouring directory (Marina parcels under Russian
  Hill, Sunset avenues under Inner Sunset). Comparing each new page's
  `parcel.analysis_neighborhood` with the directory most of the city's pages
  for that neighborhood use finds them in one pass. (2026-11-14,
  building-engineering-news)
- **In a trade journal, a numbered address is almost always an office.** In
  *The Architect and Engineer of California* about 67,000 number-plus-street
  mentions over 54 years gave 149 findings: architects', contractors' and
  suppliers' offices, repeated in every issue's advertisements and
  directories, are nearly all the rest. Screen for a verb of building work in
  the same sentence before reading anything by hand. (2026-11-15,
  architect-engineer-california)
- **A list of plates can put the name after the title.** The journal's plate
  lists print "Residence, 611 Jones Street ... Masten and Hurd" with the
  architect following the building, and the OCR breaks the line so the name
  lands beside the next entry. Reading down the column put four 1935
  remodelings on the wrong architects; read each entry across, against the
  page image. (2026-11-15, architect-engineer-california)
- **`corner.py --batch` used to print nothing for a line with no lot and no
  offset, and after 1920 that is most building news.** The 1905–1920 corner
  items gave lot sizes; the 1921–1959 ones give a storey count and a block face
  ("a six-story apartment house on the south side of Bush, west of
  Leavenworth"), and 179 of 237 entries came back with no candidate at all, most
  of them "no parcel within 4% of the lot" — a non-answer that reads like a miss. The batch now lists, for any
  line without a lot or offset, the parcels whose roll year fits, and keeps only
  those within one storey of the record's `"stories"`; entries with any
  candidate went from 58 to 136, and 37 of the batch's 66 placements came
  through the new mode. *Give every entry its storey count, and
  read "no parcel within 4% of the lot" as "you gave me nothing to match on".*
  (2026-11-17, architect-engineer-california)
- **EAS spells some streets without the punctuation and spaces they carry in
  print, and `corner.py` then says the streets "do not meet".** `OFARRELL`,
  `SEACLIFF`, `BUENA VISTA` (two words) — the crossing test fails on a name EAS
  does not hold, and the message blames the geometry. Check a street name
  against the EAS street list (`$select=street_name&$group=street_name`, about
  2,000 rows) before a batch. (2026-11-17, architect-engineer-california)
- **A sentence screen misses about one corner item in four; run a phrase-only
  recall pass after it.** Splitting OCR into sentences and requiring a street
  type beside the name dropped items whose sentence broke at a column, whose
  street type was abbreviated, or whose "San Francisco" sat in the next
  sentence. A second pass that took every "corner of", "cor." and "side/line
  of" within 350 characters of "San Francisco" and not already read found 152
  more contexts and about 70 more jobs — a third of the batch. (2026-11-17,
  architect-engineer-california)
- **When the page's permit names a different architect for the same building,
  the placement is what failed.** A 1922 notice put Milton Latham's own
  three-storey, six-apartment house on the north side of Sacramento between
  Franklin and Gough; year, storeys and side all fitted 1950 Sacramento, whose
  December 1922 permit names A. J. Horstmann for a three-storey, six-apartment
  building. That is not a conflict to record on the page — it is evidence the
  plans went unbuilt or the parcel is wrong. Leave it unresolved. (2026-11-17,
  architect-engineer-california)
- **A field the test doesn't read is a test that didn't run.** The 1913
  January–July batch stored its corners' quadrant as `extra.corner`, not
  `corner_quad`. `--retest` passed all 44 on the reach test alone and never
  asked which corner they were on. Its "ok" looked like every other "ok". One
  of the 44 sat three lots from the corner. *Before trusting a re-test, check
  that the batch uses the field names the test reads (`jq '[.findings[].extra
  | keys[]] | unique'`)*; `--retest` now accepts `corner` too. The same pass
  found the other way a placement can hide: the 1910 `offsets` file's
  `address_as_written` had the side word in place of the direction ("Bush
  street, 137 feet north of Sansome" for "north line of Bush street, 137 feet
  east of Sansome"), so a parser fed that field would have tested the wrong
  thing. Fill fields from `raw.text`. (2026-11-19, loc-newspapers)
- **The lot-area trap is most of what a corner re-test finds.** Of 13
  disagreements in 572 placements, 4 were a lot one to three lots from the
  corner with the corner lot's area, on a block of same-size lots: 260
  Mission, 2200 Clement, 1159 Clay, 5515 California. Twice the right lot was
  the corner lot with the same area and year (2250 Clement, 1055 Mason). *A
  corner placement needs the quadrant and the reach, not the area.* An area
  match only picks between lots that are already at the corner. (2026-11-19,
  loc-newspapers)
- **A street's old name can be another street's current one.** The *Call*
  of April 1910 prints "Montgomery avenue", which was Columbus Avenue until
  1909. The placement went to Montgomery Street, 1109, on the other side of
  Vallejo from the printed offset. *Before matching a pre-1915 "avenue" or
  "street" to a current name, check the renamings in RUNBOOK's renumbering
  traps.* (2026-11-19, loc-newspapers)
- **An archive's per-item dates can be wrong in a block, and an archive can
  hold the same issue twice.** Ten Noe Valley Voice items from 2004 are all
  catalogued 2004-01-01, and two 1989 issues were scanned twice under
  different identifiers. A citation built from the catalogue date would
  have put a dozen facts in the wrong month. *Before reading a run of
  issues, count the catalogue dates per month; for any month with two or
  more items, read the date off the issue's own masthead or footer, and
  compare the first 200 characters of same-month items to catch duplicate
  scans.* (2026-11-23,
  [sources/sf-neighborhood-newspapers.md](sources/sf-neighborhood-newspapers.md))
- **A business column's "formerly" clause is where a proprietor's name rides
  in.** Readers kept the new business's owner out of every Noe Valley Voice
  description and still brought back "in the storefront formerly occupied
  by Jim Proby Inc." and "the space Lisa Violetto Designs had used". *In the
  audit, list every capitalised two-word name across the published
  descriptions and read the former-occupant clauses, not only the subject.*
  (2026-11-23)
- **An Internet Archive `_page_numbers.json` is generated on request.** It
  took 50 seconds or more per item where the hOCR files took one, so a
  fetcher that asked for all three per issue ran at a sixth of the speed.
  *Fetch the hOCR search text and page index in bulk; fetch page numbers
  afterwards, in parallel, for the cited issues only.* (2026-11-23)
- **Parallel readers need one brief and one mechanical re-check.** Five
  subagents read 37 volumes of park reports in under 15 minutes from a
  single written brief (where the text is, what to take and not take, a
  fixed JSONL record with `vol`, printed `page`, OCR `line` and a verbatim
  `raw` of at most 40 words). Their line numbers drifted by up to 80 lines
  on bound-in committee reports, and one reader added two attributions from
  its own knowledge, flagged only in a note. *Re-check every `raw` against
  the OCR within ±40 lines of the cited line before building the findings
  file, re-anchor the misses by grep, and drop anything a reader marks as
  not from the text.* (2026-11-25,
  [sources/sf-municipal-reports.md](sources/sf-municipal-reports.md))
- **A report that names features, not addresses, is placed by the place
  pages.** A park commission writes "the Lodge", "Stow Lake", "the
  Children's Quarters"; none has a street number, and each has a place page
  under its present name. *Map old names to place pages once, in the
  dossier, and file what has no page as unresolved, not as a reason to
  seed one.* (2026-11-25)
- **In printed minutes, date a measure by the running head, not by any date
  in the text.** The Supervisors' Journal writes continuances and hearing
  dates ("continued to Monday, November 7, 1966") in exactly the form of a
  meeting date, so a case-blind date matcher moved 19 of 448 measures to the
  wrong meeting. *Match only the upper-case page head ("MONDAY, OCTOBER 24,
  1966"), and check it against the next head after the measure.*
  From about 1985 the head is printed in title case ("Monday, May 6, 1996"),
  so case is no longer the test: *take a head only from a line that holds
  nothing else, and only in a year most of the item's heads carry* (an OCR
  "1964" in a 1984 volume otherwise dates its measures twenty years early).
  And *dehyphenate only lowercase-hyphen-newline-lowercase*: joining every
  line-final hyphen swallowed the head lines whole (7 of 261 found).
  (2026-11-26, 2026-12-23, [sources/sf-supervisors-journal.md](sources/sf-supervisors-journal.md))
- **A council's own leases are an address index of public use.** Zoning was
  the obvious target in the Supervisors' Journal and yields almost nothing
  before 1960 (rezonings were written by frontage); the city's leases of
  storefronts and floors — branch libraries, health centres, civil-defence
  offices — are numbered, dated and purpose-stated, and gave 40 of 60
  published facts. *In any body's minutes, scan every measure title for a
  street number before deciding which kind of measure to read.* (2026-11-26)
- **A held trade-journal row can be read against its page without the
  volume's 90 MB djvu.xml.** The Internet Archive's full-text search,
  `https://<server>/fulltext/inside.php?item_id=<id>&doc=<id>&path=<dir>&q=<item number>`
  (server and dir from `/metadata/<id>`), returns each hit's page and word
  box; crop that from
  `https://<server>/BookReader/BookReaderImages.php?zip=<dir>/<id>_jp2.zip&file=<id>_jp2/<id>_<leaf>.jp2&id=<id>&scale=1&rotate=0`.
  Its `page` is the jp2 leaf, not the citation's `n` index (about n+1). The
  index misses some entries; for those, a djvu.xml `OBJECT`'s position *is*
  the `n` index, and its image is `https://archive.org/download/<id>/page/n<N>.jpg`
  at the djvu's own pixel size — the jp2 leaf can be five off (n816 is leaf
  0821), so never mix the two. *Search by item number, accept a hit only
  where the text starts with `(<item>)`, and look at every crop: two of 55
  landed on the wrong entry.* (2026-11-28,
  [sources/building-engineering-news.md](sources/building-engineering-news.md))
- **The image check changes the fact, not just the wording.** Of 55 held
  permit rows read against the page, one carried the next entry's
  contractor and cost across a column break ($16,178 and the wrong builder
  for $9,250), one had its item number misread, and one cost was off by
  $200; and nearly half were kept back on what the image and the page said
  together — a second permit for the same lot by another builder, a repeat
  of an entry already on the page, a storey or unit count the roll
  contradicts. *A held row's description is a parse, not a reading; never
  publish one on its parse.* (2026-11-28)
- **The 1909 renumbering was not the only one, and a city's own roster
  shows it.** The fire department's rosters moved Pacific Avenue 1616→1648 and
  Oak 1120→1152 between 1895 and 1899, with smaller shifts on McAllister,
  Post, Bush and California — and the 1899 numbers are today's. A run with a
  serial source that lists the same institution every year (fire companies,
  schools, churches, post offices) can **date a renumbering by watching one
  occupant's number change**, and can trust a pre-1909 number only from the
  first year it matches a building other sources identify. And where the
  record also measures the lot, the measurement wins: the roster's "38
  Bluxome" is today's 36. (2026-11-29,
  [sources/sffd-reports.md](sources/sffd-reports.md))
- **Minutes are read by their headings first.** A commission's minutes run
  to tens of thousands of lines a year, mostly people talking; the
  resolutions are the facts. Extract every `RESOLUTION NO.` heading with its
  title, filter the titles for building words (demolish, construct,
  acquire, dispose, name, fire, earthquake), and read only those bodies:
  50 volumes of Housing Authority minutes became 2,314 headings, 182 bodies
  and 19 facts in one sitting. Take the adoption date from the resolution
  itself — the nearest meeting header can be the next meeting's. (2026-11-29,
  [sources/sf-housing-authority.md](sources/sf-housing-authority.md))

- **A report that names a building but gives no address can still be placed:
  run `check.py --find "<building name>"` first.** The 1946 DPW report says only
  that "the Butler Building" was being rebuilt for I. Magnin. `--find` turned up
  two *Building and Engineering News* permits (1917, 1918) at "SW Geary and
  Stockton". That corner is block 0314, whose page already recorded I. Magnin.
  The findings corpus is a gazetteer of old building names. The unresolved
  entries count too, because they keep the corner as the source wrote it. Name
  both sources in `resolution.method`. The same goes for a municipal "Car Barn"
  or a "Pumping Station #1": the page's own earlier record is the second
  witness.

- **"Claimed: nothing" in a dossier on `main` does not mean nobody is
  reading.** A scheduled run picked the *Daily Pacific Builder*'s next batch
  while another session was reading the same leaves on its own branch. The
  two merged PRs and the run's PR all covered 25 September – 15 October 1908,
  and its rebuilt batch from 16 October was overtaken the same way an hour later
(PR 838), so it published nothing and kept only the pipeline and this check. *Before reading,
  list the open PRs and the branches pushed in the last day that touch the
  source's dossier or findings directory, and `git fetch origin main` again
  before publishing.* The double reading was useful once: compared over 423
  contracts, the two placed every common contract on the same parcel but
  read a different cost on 38; over 16 October – 5 November, 237 compared,
none on different parcels either. ([sources/daily-pacific-builder.md](sources/daily-pacific-builder.md))
- **A source's pipeline kept outside the repository is lost to the next
  session.** The Daily Pacific Builder dossier named eight scripts "in the
  project's shared files". A cloud session had none of them and had to
  rebuild the paragraph pipeline before it could place a row. *Commit a
  source's placement and publish scripts under `research/tools/` (see
  `tools/dpb/`), and keep only the hand decisions out of them.*
- **`corner.py --retest` can measure from a misplaced node.** At Haight and
  Cole it put the lot of 1667 Haight at 10–60 ft from the corner. The record
  said 120 ft, and EAS puts the parcel third from the corner, behind
  1685–1699 and 1677–1681. *Before retracting a DISAGREES, list the EAS
  numbers on the block face in order from the cross street. The order
  survives a bad node.*
- **`seed-list` skips a directory with a stale `index.html` left by another
  branch.** Rebuilding a batch on a fresh checkout of `main`, the run's first
  seed reported "left 7 existing", because the gitignored HTML from the
  abandoned branch was still on disk. *Before seeding on a branch you
  switched to, delete the page directories whose only file is a generated
  `index.html`. Not every directory without a `data.json`: a place's
  `assets/` folder has none and holds a tracked photo.*
- **A serial number is not a key when the paper's count slips.** The *Daily
  Pacific Builder* of 8 August 1910 went from contract 2987 back to 2888 and
  counted on from there, so a hundred numbers were printed twice within a
  month. One reader "corrected" its run by adding 100 and collided with the
  next reader's genuine numbers. *Cite the number as printed, key rows by
  leaf (or issue) and number, and tell parallel readers before they start
  that numbers are recorded exactly as printed.*
  ([sources/daily-pacific-builder.md](sources/daily-pacific-builder.md))
- **A building-contract column has a twin a day later.** The San Francisco
  Call printed the same recorded contracts the trade daily did, and the
  `loc-newspapers` passes had already put many of them on pages. `--overlap`
  catches them by wording only when the builder and cost repeat. *Before
  publishing a contract list, expect the general press's contract column to
  have covered it: decline the repeat, keep only what it left out (usually
  the architect).* (2026-12-02)
  It has a second twin from 1911: *Building and Industrial News* printed the
  same recorded contracts and permits within a week or two, and its 1911
  volume is published. On the Daily Pacific Builder's January–February 1911
  lists, 24 of 86 resolved contracts were already on the page from one or the
  other, mostly under different wording. *Before publishing a contract list
  of a year another trade weekly covers, print each target page's entries
  within a month of the contract and read them, not only `--overlap`'s
  scores.* (2026-12-03)
  *When a contract column's OCR has lost the location, the page image usually
  has not.* Cropping each unresolved row from the Library of Congress page
  image and reading it recovered a measurable location for about 70% of
  1,723 rows of the 1906–1913 *Call*, and the lot engine then placed about a
  third of those on one parcel. One in five of the placed rows was already
  on the page from a trade paper: read the page before publishing.
  (2026-12-04, loc-newspapers)
- **A held fact is `unresolved` with `extra.placed_apn`, never `resolved` and
  `pending`.** The 2023–26 Planning Commission batch left 97 decisions on
  parcels with no page as resolved and pending. They filled `--stats`' open
  column as if they were unpublished work, and `--held` — which reads only
  unresolved entries — could not see them, so a parcel that got a page from
  another source did not get its Commission decision. `check.py` now fails a
  resolved, pending finding whose page does not exist. *A run's last step
  for anything placed but not published is the held form, with the reason in
  `resolution.note`.* The same take-up found 7 of 24 overdue held facts from
  other sources were repeats of entries already on the page (the trade paper
  had the same contract): read the page before publishing a held fact, not
  only the source. (2026-12-06)
- **An Internet Archive item is named for its last issue — except when it
  isn't.** In the Edwards Abstract collection the 1915 volume is
  `…_1915-01-04_no-7427-no-7129`: named for its *first* issue, its numbers
  printed high-to-low, and the scan bound backwards (31 December at image n5).
  *Read the item's `year` field and two mastheads before planning batches;
  never infer a volume's span or order from its identifier.* (2026-12-16,
  [sources/edwards-abstract.md](sources/edwards-abstract.md))
- **Two sessions can take the same volume.** The 1915 Edwards volume was
  read twice in parallel, by two scheduled runs that each picked "the next
  batch the dossier names" before either had merged; the second PR then
  conflicted on 80 files and was cut to the 79 pages the first had not
  reached (`edwards-1915s`). *Before starting a batch, list open PRs and
  branches for its source id (`gh api repos/{owner}/{repo}/pulls`), and say
  in the dossier's header which batch you have claimed while you read it.*
  (2026-12-18, [sources/edwards-abstract.md](sources/edwards-abstract.md))
- **An APN-less condominium page hides from the placement tools.** `place.py`
  and `corner.py` look a parcel's page up by `data.json`'s `apn`; a
  condominium page (1001 California, 2550 Gough) has none, so a fact placed
  on its lot was held "for a page" it already had, and `check.py --held
  pages`, which also knows the page by its lot, listed it as overdue at once.
  *Run `--held pages` before closing a batch; whatever it lists from your own
  batch is a page the placer missed.*
- **An Internet Archive item is named for its last issue, not its first.**
  The Edwards Abstract dossier said for months that no 1906 volume was
  scanned; the item `…_1907-12-30_no-4539-no-5015` begins on 5 June 1906, and
  its metadata `year` field says so ("1906-06-05 -- 1907-12-30"). Seven months
  of post-fire rebuilding contracts sat in an item filed as 1907. *Before a
  dossier says a year is not scanned, read every item's `year` (or its first
  masthead), not its identifier.*
  ([sources/edwards-abstract.md](sources/edwards-abstract.md))
- **A heading search misses issues; readers checking gaps find them.** On the
  1906 Edwards issues the OCR found the contract section by its heading in 143
  issues; the heading is misprinted ("BUILING", "BUILLING") or under another
  name ("BUILDERS CONTRACTS") in others, and readers told to look at any gap of
  more than five leaves between their assigned leaves found six more issues.
  *Give readers the leaves found and the rule for the gaps; don't trust a
  heading search to be the issue list.*
- **Readers keep a private name out of their reply, not only their output.**
  A reader correctly wrote every private owner as "private" in its file, then
  quoted one owner's name in its hand-back summary as an example of what it had
  withheld. The summary lands in the session transcript, not in the repository,
  but it is still the name. *Say in the brief that a private name appears
  nowhere — output, notes or the reply — and give a placeholder for examples.*
- **A trade journal's twin list carries a different total.** Matching the
  *Call*'s 1906 contract list against the Edwards Abstract by cost alone
  missed the same filing where the *Call* printed no cost, or a different one
  (the Call's "M. Hohn & Son … $43,910" for Edwards' Holm & Son $41,330 at
  1390 Larkin). *Match a repeat on cost within 60 days or the contractor's
  surname within 30* (`tools/edwards/repeats.py`), and expect a residue the match can't
  see.
- **A corner with an offset after it is not the corner lot.** "NE Sacramento &
  Leavenworth 137-6 therefrom N 70 x E 20" parsed as the NE corner with no lot,
  and the corner rule put a 1907 contract on the corner parcel, whose building
  is a 1909 contract's flats. `parse.py` now refuses "therefrom". *Before
  publishing, list every corner placement with no lot and read its printed
  location: anything after the two streets that is not a lot size is a
  measurement the placement ignored.* (2026-12-12,
  [sources/edwards-abstract.md](sources/edwards-abstract.md))
- **A parcel `corner.py` places on may have been retired since.** Three 1907
  placements were on parcels whose roll ends in 2016–2024 (181 Fremont, now a
  2018 tower's parcel; 700 Kearny; 1900 Polk); `resolve_eas.py apply` on the
  parcel's address returned a *different* APN. *When seeding, compare the APN
  the resolver returns with the one placed; a mismatch means the lot was
  redrawn and the building of the record is probably gone.*
- **Create a reader's working directory before you launch it.** Four of ten
  readers whose directory did not exist yet downloaded their first images into
  the repository root, and one swept up another reader's files there before
  putting them back. *`mkdir -p` every reader's directory first.*
- **A newspaper's copy of a recorded contract can trail the record by seven
  weeks.** The *Call*'s 1907 list printed contracts up to 48 days after Edwards
  dated them, past `repeats.py`'s 30-day window; it now matches the same cost
  within 60 days.
- **An Internet Archive hOCR page index counts characters, not bytes.**
  `hocr_pageindex.json.gz` gives each page's span of `hocr_searchtext.txt.gz`;
  slicing the gzip's raw bytes with it drifted the per-leaf hint files 5 to 19
  leaves from the images by February 1907 (every accented or curly character
  adds a byte), and four readers would have read the wrong issues. *Decode the
  text first, then slice; and before briefing readers, check two or three
  mastheads on the images against the hint files.*
  ([sources/edwards-abstract.md](sources/edwards-abstract.md))
- **A hold for a conflict is not a hold for a page.** `dpb/place.py` holds a
  placement whose roll storeys differ from the record's by two or more, with
  `placed_apn` set like any fact waiting for a page — so once the parcel had a
  page, `check.py --held pages` listed it as overdue to every later run (45 of
  the 123 overdue facts in December 2026 were these). A page doesn't settle a
  storey conflict. *A hold whose reason is not the missing page says it was
  judged ("once the parcel had a page"); `place.py` now writes that wording
  where the page already exists, and the 45 were marked.*
- **A tool a run re-runs after hand edits has to start from scratch.**
  `edwards/fold.py` folded a page's trade contracts under the main contract's
  date; run again after that main contract was declined by hand, it left the
  other entries filed under the declined one's date. *Make each marking pass
  clear its own marks first (fold.py now does).*
- **A repeat or a folded trade contract is declined, not held.** Of the 79
  overdue held facts in mid-December 2026, 20 had never been waiting for a
  page at all: Building and Engineering News permits already judged repeats
  against the image (2026-12-03), and Edwards trade contracts an earlier run
  had folded into the main contract's entry on the page. Both kept
  `placed_apn` and the held form, so `--held pages` listed them to every
  later run. *Reserve the held form for "no page yet"; a repeat or a fold is
  `resolved` with `publish.status: declined` and the reason in its note.*
  The same take-up found that **a held Building and Industrial News permit
  whose Daily Pacific Builder contract is already on the page is a repeat**
  (12 of 15 were: same work, same names, often the same cost), and one held
  permit was in Alameda ("401 CENTRAL AVE., Alameda"): the weeklies print
  East Bay entries in the San Francisco list with the city after the street,
  which the parse did not screen. *Read the page before the image, and the
  image before the parse.* (2026-12-14)

- **"Not on the Internet Archive" is a claim to re-check, not to inherit.**
  The Supervisors' Journal dossier said for weeks that volumes 3–20
  (1908–1925) were not scanned; an `advancedsearch` listing the collection
  with `fl[]=volume,year` showed seventeen of the eighteen. A title search
  misses items whose metadata puts the year in a field you did not ask for.
  Before writing "not scanned", list the collection with every date-like
  field. (2026-12-15, [sources/sf-supervisors-journal.md](sources/sf-supervisors-journal.md))
- **A building sold "for removal" is not the building the roll dates.**
  Hundreds of the city's auction resolutions sell houses off land bought for
  a school or a street. Where EAS still holds the number and the roll dates
  today's building *before* the sale, the record contradicts the parcel: the
  lot was re-lotted, or the roll's year is a placeholder. Don't publish it as
  the building's history, and don't frame it as site history either. Leave
  it unplaced. Where the roll dates today's building after the sale, it is
  honest site history. (2026-12-15)
- **Split a corpus across readers, and the readers split on a judgement.**
  Seven readers under one brief took named halls out of dance-permit lists
  in four volumes and skipped them in three, because the brief excluded
  dances and also took "a named building at a number". Where an exclusion
  and an inclusion can both claim a row, say which one wins in the brief. (2026-12-15)
- **An Internet Archive download runs at about 1 MB/s per connection; ten
  range requests run ten times faster.** The Edwards 1917 `_jp2.zip` (1 GB)
  was a 17-minute download on one `curl`; resolving the redirect to the
  `dnNNN.ca.archive.org` URL and fetching the remainder as ten `curl -r`
  ranges in parallel, then concatenating, took about a minute, and
  `zipfile.testzip()` passed. The jp2 leaf is `_NNNN.jp2` with the color card
  at 0000, so image n is leaf n+1; check one against `scandata.xml`'s
  `addToAccessFormats` before converting. (2026-12-18)

- **A "does the page already carry this name" check must flatten punctuation
  on both sides.** The 1913-1940 directory run stripped punctuation from the
  page text by deleting it, so "St. Thomas" became "st  thomas" with two
  spaces and never matched the candidate "st thomas"; 53 names the pages
  already carried came back as new, and `check.py --overlap` caught them at
  100% only after they had been written. Replace punctuation with a space,
  collapse runs of spaces, drop apostrophes (straight and curly) and dump the
  page with `ensure_ascii=False` so `L’Ami` is not `l u ami`. Then run
  `--overlap` before the write, not after. (2026-12-19)

- **A fiscal year is not a date, and "2010-11" is November 2010 to every
  reader downstream.** A report bound by fiscal year invites `"date":
  "2010-11"`, and a publisher that copies a finding's date onto the page
  prints it as a month. The 2010-13 Public Works run did exactly that before
  the diff showed it; the Park Commissioners batch had written 345 such dates
  into its findings and was saved only because its pages were hand-written
  as spans. `check.py` now refuses a `YYYY-YY` date whose second part is the
  next year when its precision is not `month` or `day`. *Write a fiscal year
  as the span `2010–2011`, in the finding and on the page.* About 38 page
  entries carry the shape already; most are real months, but
  `coast-review-1905-06`'s are fiscal years and render as June 1905.
  (2026-12-20, [sources/dpw-annual-reports.md](sources/dpw-annual-reports.md))

- **An institution's own periodical prints its officers' home addresses in
  every issue, and those are the densest street numbers in it.** The
  *Pacific Churchman*'s masthead, auxiliary and committee lists give a
  member's house number on nearly every page; a numbered-address screen
  surfaces them first and a building screen still trips on them. *Screen an
  institutional paper on the institution's names plus a building word, never
  on street numbers, and drop the lists unread.* Its building facts are by
  parish name and corner, so the placement is the church-class parcel at the
  corner (`corner.py`) with the roll year as the check — and the numbers it
  does print were wrong twice in 33 (a neighbour's house, the wrong street).
  (2026-12-21, [sources/pacific-churchman.md](sources/pacific-churchman.md))
- **A name key must be case-blind as well as punctuation-blind.** The
  directory parser stripped *Hotel* from a name with a case-sensitive regex,
  so a 1939 entry printed in capitals, `HOTEL MARK HOPKINS`, kept "hotel" in
  its key and came back as new to a page that already named the Mark Hopkins.
  Strip words with `re.I`, and lowercase before comparing. (2026-12-26)
- **Don't pipe a script that writes into `head`.** `curate.py … --write |
  head -1` printed its first line and exited clean: `head` closed the pipe,
  the script died of SIGPIPE on its next print, and neither the findings file
  nor a single page was written. Send a writer's output to a file and read
  the file. (2026-12-26)
- **A merge glob can swallow its own last output.** `merge hot-*.json --out
  hot-merged.json` read the previous `hot-merged.json` back in on the rerun,
  and a candidate the fixed matcher had dropped came back from it. Give the
  output a name the glob cannot match, or delete it before rerunning. (2026-12-26)

- **A landscape table in an Internet Archive scan reads as noise in its
  `_djvu.txt`, so a grep sweep calls a list-heavy report "statistical".** The
  SFPL sweep of 2026-11-30 passed over SF Planning's *Housing Inventory*
  because its text held almost no street numbers; the completed-project lists
  were all there, printed sideways. *Before writing a scanned report off for
  want of addresses, look at the page images of its tables (or re-OCR them
  upright with `research/tools/sf-housing-inventory/ocr_page.py`).* Even the
  re-OCR drops table cells, so transcribe numbers from the image. And check a
  housing source's placements against `sf-mohcd-affordable-portfolio` by date,
  not wording: the overlap scan missed 16 affordable completions the pages
  already carried. (2026-12-27,
  [sources/sf-housing-inventory.md](sources/sf-housing-inventory.md))

- **A record that gives an assessor block and a land area, but no street
  number, can be placed as firmly as an address — if the page agrees.** The
  1941 city property valuation prints only block, building and square feet;
  the roll's `lot_area` on the same block matched the printed area to the
  square foot for most schools and firehouses. Two area-only matches (no name
  on the page) were a store building and a commercial block, so the
  firehouse stood on another lot of the block. *Require the block, the area
  within 3%, and the page naming the building or its use; with area alone,
  read the page's timeline before writing.*
  ([sources/sf-city-property-valuations.md](sources/sf-city-property-valuations.md), 2026-12-24)

- **Write a dated fact's sentence without its year.** `--overlap`'s "by its
  own date" scan flags every description that repeats the year the timeline
  label prints, and taking the year out afterwards can leave a sentence that
  no longer says what it meant ("A school building stood here in 1941" under
  a 1918 label). *Draft the sentence for the label from the start: "was put up
  here; it still stood in 1941."* (2026-12-24)
- **A possessive slips past the source-voice check.** "The city's 1909
  inventory of its property put the cost of this firehouse at…" reached four
  pages: `SOURCE_VOICE` wants *the/this/its/a* before the noun and has no
  *put*. Widening it to any possessive fires on 84 existing pages ("the city's
  survey identifies…", most of them North Beach context-statement facts), so
  only the inventory shape is checked now (`SOURCE_VOICE_POSSESSIVE`) and the
  general one is a backlog issue. *Before you widen a phrasing check, run it
  over the corpus: a pattern that fails the build on day one gets reverted.*
  (2027-01-01, [sources/sf-municipal-reports.md](sources/sf-municipal-reports.md))
  *Closed 2027-01-02 (#1030):* `SOURCE_VOICE` now takes any possessive and
  the verbs *puts, documents, names, treats, uses*; `SOURCE_VOICE_POSSESSIVE`
  is gone, folded into it. Widening the verbs found 144 more entries than the
  issue counted ("whose North Beach work the city's survey documents" alone was
  97), so **count a widened pattern's hits before you scope the fix**, not after.
- **A page's copy of a description drifts from its finding.** Replacing each
  flagged finding's old sentence on its page missed pages whose text had been
  reworded since publication (20 California carried "the city's survey names
  it the Marine Building", which its finding no longer said), and two pages
  carried the slip under findings that were already clean. *After a
  findings-driven rewrite, grep the pages for the offending phrase itself* —
  `check.py` only reads findings, and `validate.py` does not know the pattern.
- **A city property inventory places land, and land fits a place page or a
  whole-block parcel.** The 1909 *Real Estate Owned by the City* bounds each
  park or lot by its four streets; 17 of the 24 pages it reached were park
  place pages, and the others were public buildings standing on a whole
  former city block or tract (135 Van Ness is all of the 1905 library block).
  *Check a four-street entry against the place page or a block-sized parcel;
  a single lot bought into a park is not placed unless today's lot lines
  match.* (2027-01-01)
