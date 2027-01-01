# The runbook — how a research run works

One document. Everything a session needs to do the work, in the order it gets
done. The rules behind it are in [AGENTS.md](AGENTS.md); this is the procedure.

**A run is one source taken as far as it goes in one session** — material on
disk, facts extracted, addresses resolved, pages published, work checked, books
closed. Not one stage. Not one handoff. The whole chain, for as much material
as a session can hold.

**Read the step you are on.** A mining run walks 1–6 in order; a prospecting
run is a different document from "A prospecting run" down.

| Step | section |
|---|---|
| — | [Sizing a run](#sizing-a-run) · [Picking the run](#picking-the-run) |
| 1 | [Get the material readable](#1-get-the-material-readable) — and the [access traps](#access-traps-this-project-has-already-paid-for) |
| 2 | [Read it — findings out](#2-read-it--findings-out) |
| 3 | [Place it — an address becomes a parcel](#3-place-it--an-address-becomes-a-parcel), incl. [the renumbering traps](#the-renumbering-traps) |
| 4 | [Publish it](#4-publish-it) — and [the rules that catch publishers out](#rules-that-catch-publishers-out) |
| 5 | [Check it](#5-check-it) |
| 6 | [Close the books](#6-close-the-books) — and [the PR body](#the-pr-body) |
| prospecting | [Judge a source on four things](#judge-a-source-on-four-things-in-this-order) · [Two gears](#two-gears--picking-the-wrong-one-wastes-the-run) |

Traps a step has already cost someone are in
[LESSONS.md](LESSONS.md) — grep it before a step, not after.

## Sizing a run

**Take more, not less.** A session should end with a source measurably further
along, not with a stage completed and five open questions handed to the next
agent. The old habit here was one stage per session, and it cost more in
handoff bookkeeping than it saved in focus.

So: pick a batch, and if taking it end to end would leave most of the session
unused, **take the next batch too.** Two context statements read, resolved and
published beats one read and handed off. A collection split by decade means
three decades in a run, not one.

The only reasons to stop short of publishing:

- The material genuinely ran out (a five-page report is a five-page report).
- You hit something that needs a person — a paywall, a licence, a presentation
  decision. File it (see [Filing work](AGENTS.md#filing-work)) and finish
  everything that doesn't depend on it.
- The batch turned out far bigger than it looked. Then finish the part you
  read, close its books completely, and say exactly where you stopped.

**Never stop at "resolved."** A findings file full of resolved entries that
nobody published is the single most expensive state this module can be left in
— see [LESSONS.md](LESSONS.md).

## Picking the run

1. **An open loop.** `python3 research/tools/check.py --stats` prints an
   `open` column: resolved findings with nowhere marked. That is finished work
   sitting unpublished. Clear it first — it is the cheapest value on disk.
   The same footer counts **held facts whose parcel now has a page**
   (`check.py --held pages` lists them): the news and merchants pipelines seed
   pages without taking held facts up, so these collect between runs. They are
   the same kind of loop; take them up as `research/AGENTS.md` → Facts held
   for a page says.
2. **An open issue** naming a specific document, batch or report. Prefer a
   source already `open` in the register: its dossier records the traps you'd
   otherwise pay to learn.
3. **The next batch the dossier names.** Every dossier's coverage note says
   what is left. That is the queue when no issue exists.
4. **An unaudited first batch** from a source that has published once. Step 6
   below says why that one matters more than the others.
5. **A prospecting run** — when the register is thin on `high`
   search-invisibility sources, or leads have piled up untriaged.
6. **Fix the module.** If the structure is fighting the work, change it. See
   [AGENTS.md → This module improves itself](AGENTS.md#this-module-improves-itself).

**Skip any batch the dossier marks claimed.** A `**Claimed:**` line in a
dossier's header names material someone else is reading — an external reader
or a person — and since when. It is not in the queue at any rung of the
ladder: take the next thing instead, and never read, re-read or "help with"
claimed material. Only the person who set the claim lifts it. **Skip a batch an open PR is already on**, too:
list open PRs (`gh api repos/{owner}/{repo}/pulls`) and look for the source id
before you start — the 1915 Edwards volume was read twice in parallel.

**Claim a long read on `main` before you start it.** The open-PR check cannot
see a read that has no PR yet, and a volume read from page images runs for
hours before it has one: the 1917 Edwards volume was read twice that way, a
week after the 1915 one. So when a batch will take more than an hour to read,
before acquiring anything:

1. `git fetch origin main`, and read the dossier **on `origin/main`**, not on
   your branch, for a claim on the batch. List the open PRs and the remote
   branches touched in the last few days
   (`git for-each-ref --sort=-committerdate refs/remotes/origin | head -30`)
   and look in each for the source id.
2. Add one line to the dossier, in exactly this shape, in a PR that holds
   nothing else, and merge it as soon as `validate` is green:

   `- **Claimed (YYYY-MM-DD):** batch `<batch-id>` (<what it is, with the item id>), by <who>, branch `<branch>`.`

3. Fetch `main` again after the merge. If another claim on the same batch got
   there first, yours is the one to withdraw.

The PR that publishes the batch deletes the line. `check.py` fails while a
dated claim and a findings file for its batch both exist, so a second reader's
PR goes red and the claimant cannot forget to lift the claim. A dated claim
lapses 14 days after its date; renew the date if the read is still going. If
you find a batch someone else claimed half-read on your own disk, stop and
keep only what their batch turns out to lack, as a supplement.

Say which you picked and why in a line or two, then do it.

---

# A mining run

## 1. Get the material readable

**Skip this step** if the source is already on disk or read live off the web —
say so in the dossier and move on.

Read the dossier first, and **assume its access notes are a hypothesis.** Fetch
one item and confirm it is what you think it is before planning batches — by
year, by issue, by volume, by block, by decade.

Fetch politely: rate-limit, back off on failure in tens of seconds rather than
five, resume from `state.json` rather than restarting, and stop if you are being
throttled. Honour `robots.txt` and terms of use. A source that forbids automated
access is a `needs-human` issue, not a workaround.

Normalize just enough for the next step: PDFs to text, one file per logical
unit, filenames that map back to a citation. A file you can't cite is a file you
can't use.

Material goes in `research/corpora/<source-id>/`, which is **gitignored**, with
a `state.json` recording what has been fetched.

### Access traps this project has already paid for

- **`WebFetch` returns nothing usable for many PDFs.** Fetch the bytes and
  extract text (`pdftotext`, `pypdf`).
- **SF Planning serves some documents from an M-Files vault**, where the
  `SharedLinks.aspx` URL returns an HTML shell, not the PDF. The real file is at
  the REST path the page's own script names. Worked examples for the Dogpatch
  survey and the Glen Park evaluation are in
  [sources/sf-context-statements.md](sources/sf-context-statements.md).
- **Cite the form a reader can use, fetch the form that works.** Where they
  differ, record both in the dossier and say which is which.
- **Drafts and finals coexist**, and the final sometimes still says DRAFT in its
  page headers. Take the file the adopting body listed; name it in the dossier.
- **A per-read timeout never fires on a slow trickle.** Read against a
  wall-clock deadline. (Same lesson as the DataSF notes in
  [../DATA-SOURCES.md](../DATA-SOURCES.md).)
- **Downloading for analysis is not publishing.** What may be published is
  facts, re-expressed — never the source's sentences, never a scanned page in
  `assets/`, never imagery whose licence doesn't permit redistribution.

## 2. Read it — findings out

Write `research/findings/<source-id>/<batch>.json`, valid against
[schema/finding.schema.json](schema/finding.schema.json). Rules and worked
example: [findings/README.md](findings/README.md).

- **A script you write to sweep or curate a source is committed** under
  `research/tools/<source>/`, and the dossier names it. A path outside the
  repo is gone by the next session.
- **Read the whole batch.** Not a sample, not until you have "enough." Report
  the yield as counts in `coverage`.
- **One entry per fact, not per passage.** A classified ad giving a number, a
  date and a room count is one finding with those fields, not three.
- **Address as written, always.** `address_as_written` keeps the source's own
  words ("1311 Alabama street", "Howard st. bet. 20th and 21st"). Parse into
  `street_number` / `street_name` / `street_type` only where the source is
  unambiguous, and **never "fix" a number you think is an OCR error** — record
  it as written and judge it in step 3.
- **Keep the check material.** Cross streets, lot dimensions, block faces,
  neighbouring numbers. These are what confirms a match later; drop them and the
  finding usually dies.
- **Every entry carries its citation locator** — the corpus file path *and* the
  public citation URL or label a page would print. "The archive" is not a
  citation.
- **Quote sparingly.** `raw.text` is the shortest span that justifies the
  extraction. It exists for steps 3 and 6; it never reaches a page. In a list
  (owner, then contractor, then work), check **both ends**: start after the
  owner, and end at the entry's own amount, or its next entry's owner rides
  in on the tail.
- **People:** buildings, contractors, architects and named firms. Not residents,
  occupants or owners — **at extraction time, not later.** See "Privacy — hard
  limits" in the root [AGENTS.md](../AGENTS.md).
- **Zero findings is a valid outcome.** Write the file with an empty `findings`
  array and a truthful `coverage` block. That result stops the next run
  re-reading the same haystack, which is worth almost as much as a hit.

Name the batch after the citable unit that was read: `sn85066387-1895.json`,
`japantown-hcs.json`, `vol-31-no-2.json`.

**Don't open an existing findings file to see how it's done** — take the shape
from the schema and the worked example, both small, and a real batch from
`check.py --peek`. The files in `findings/` run to megabytes; what each one
holds is in [findings/INDEX.md](findings/INDEX.md), and
`research/AGENTS.md` → "Never read a findings file whole" says how to get
entries out of one.

## 3. Place it — an address becomes a parcel

**Most of the mistakes this project can make live in this step**, so the bias is
toward `unresolved`. Each entry ends `resolved` (with `apn`, `path`,
`eas_address`, `method`, `checked_on`), `unresolved` (with a note saying what is
missing) or `rejected` (with a note saying why it never can resolve).

### Do the mechanical half with the tool

[`tools/resolve_eas.py`](tools/resolve_eas.py) does the joins over a whole
findings file — EAS lookup, parcel confirmation against `sf-parcels` and the
roll, the lowest-number rule, the comparison between a record's two addresses —
and writes a `resolution` for every entry with the reason in `method`:

```bash
python3 research/tools/resolve_eas.py fetch    research/findings/<id>/<batch>.json
python3 research/tools/resolve_eas.py report   research/findings/<id>/<batch>.json
python3 research/tools/resolve_eas.py apply    research/findings/<id>/<batch>.json
python3 research/tools/resolve_eas.py manifest research/findings/<id>/<batch>.json
```

`manifest` writes `research/manifests/<batch>.json` — the resolved parcels that
have no page yet, in the shape `seed_pages.py seed-list` reads, leaving out any
finding already marked `publish.status: "declined"`. Run it after `apply`, and
after recording the declines you already know — a sale on a parcel the roll
says was rebuilt, a bare lease — or it seeds pages for them; step 4 seeds from
it. **Group its parcels by the roll's
`property_location` before seeding**: a tower on an assembled block keeps its
lots, each still carrying a demolished predecessor's number in EAS, and each
comes off the roll with no build year, no storeys and the tower's address. One
downtown batch would have seeded eleven pages for two buildings that way. The
lots that carry their own year are the buildings the project kept, and those do
want pages.

Add **`--area-from-nhood`** to `report`, `apply` and `manifest` together when
the site has few or no pages on the streets in the batch. Without it the
resolver files each new page under the area of the *nearest published page*,
which is right where the site has settled a street and scatters a whole
corridor where it hasn't — North Beach came back split across six directories
on the strength of three pre-existing pages. With it, the analysis neighborhood
the assessor and EAS give the parcel decides, every method says which rule
chose the directory, and a directory the site does not use yet is flagged in
the method for the publisher to confirm.

`report` also prints, under the per-finding lines, **the record's own parcel
against the one it resolved to** — the only check in the tool that tests a
finished resolution instead of producing one. It needs
`assessor_block_as_recorded` and `assessor_lot_as_recorded` on the findings, and
it separates a *re-lotting* since the record was written (same block, ordinary)
from *another block* (usually a digit a scan lost, sometimes the record's own
error). **On any source read from a scan, put the printed block and lot on every
finding and read every "another block" line** — that is what stops an OCR digit
becoming a page. Put it only where the record prints it *for that building*,
though: a survey or an environmental report states its own site's parcel and
then rates twenty buildings on other blocks, and carrying the site's parcel onto
those makes the scan print re-lottings and block crossings that are artefacts.
Noise here is worse than silence, because the scan exists so a real lost digit
stands out.

A condominium is no longer a reason to stop (#446): an address on one
condominium map's units resolves to the building's path, and `seed-list` writes
the building with a page per unit. It then lists **every resolution that landed
on one of several parcels sharing a point that are *not* one condominium's
units** — an address that joins to one active parcel while a sibling row ("19 A"
beside "19") shares that point with a parcel of another map. Nothing declines
these, because airspace lots of one building look the same; read each and mark
a wrong one `unresolved` with `by_hand`. It lists **every condominium
resolution whose unit the roll files at another street number, where EAS puts
the recorded number on no parcel of that unit's map lot** (#557): one map lot
can hold several buildings, and a point that reaches the tower next door would
seed the recorded address as a page made of the neighbour's units. Look for a
parcel of the address's own before applying. It also lists **every resolution onto a
parcel with no row on the secured roll** — usually a condominium's original
lot, which EAS still carries the street number on while the building's units
sit on `<block>C…` lots; `seed-list` skips these silently, so settle them
before `manifest` (`seed_pages.py condo <page> --lots …` writes the building).

**`extra.record_date` is the year the *record* was written, and it turns off the
renumbering guard.** The guard refuses a pre-1910 date resolved on the EAS join
alone, which is right for a source writing an address down while the old
numbering was in force and wrong for a modern document about an old building —
a 1976 National Register nomination gives 1976's number for an 1880 house, and
without the field the guard refuses it for a renumbering that had already
happened. Set it wherever the source states when it was written; the method then
says so, and still prints the assessor's year for the parcel, because a modern
number can still point at a later building on the lot. It is opt-in, so leaving
it off is exactly the old behaviour.

**A second address the record states goes in `extra.address_note_as_recorded`** —
a corner building the source gives on both its frontages, or an archivist's note
disagreeing with a catalogue title. Where the primary lookup finds no EAS record
at all, the tool now looks the second one up too and says which parcel it lands
on, leaving the by-hand call to you. It does not resolve on it: deciding the two
addresses are the same building is a reading of the record, not a join.

**A range goes in `extra.address_range_as_recorded`, never in `street_number`.**
The resolver reads the range from that field and looks `street_number` up
literally, so `"street_number": "809-811"` comes back "EAS has no address near
it on this street" for an address EAS holds on one parcel. Put the range in the
extra field and the low number in `street_number`; `check.py` fails an
unresolved finding that gets this wrong.

It declines rather than guesses: no EAS record, a range now split across
parcels the record does not choose between, a condominium's worth of parcels on one point, or two recorded
addresses that are both real all come back `unresolved`. **A resolution you
then make by hand must carry `"by_hand": true`** — `apply` recomputes
everything else, so an unmarked hand judgement reverts to `unresolved` the next
time anyone runs it. The pre-1910 refusals are the common case: the guard now
prints the assessor's `year_property_built` for the parcel the join chose
against the record's own date, which is usually enough to decide. **`report` before
`apply`, and read every conflict it prints** — the tool does the lookups, you do
the judgement. A street the source spells its own way is mapped onto EAS's
spelling where squashing punctuation finds it, and otherwise needs an explicit
`--alias RECORDED=EAS`, which it states in the method.

### A corner, not a number

Building news locates new construction by corner — "the southeast corner of
Bush and Mason" — and the resolver has nothing to join on, so these come back
`unresolved` from `report`. They are usually the best entries in a newspaper
batch, because they carry the architect. Place them by hand:

```bash
python3 research/tools/corner.py BUSH MASON --year 1912
```

It lists every parcel within about 60 m of the intersection with the roll's
build year, storeys and lot area, Planning's building name and any existing
page. For a record that says "between Hyde and Leavenworth", or gives an
offset further up the block than the corner radius reaches, `--to` lists the
whole block face instead:

```bash
python3 research/tools/corner.py CALIFORNIA HYDE --to LEAVENWORTH --year 1911
```

**A batch of corners goes through `--batch`**, one JSON line per record:

```bash
python3 research/tools/corner.py --batch corners.jsonl
# {"id": "0012", "a": "WASHINGTON", "b": "HYDE", "to": "LEAVENWORTH", "lot": "38:9x137:6", "year": 1910}
```

A record that gives a direction and never names the far street — "183 W of
Guerrero", which is nearly every building-contract entry — takes `dir`
instead of `to`, and the block face is measured the same way:

```bash
# {"id": "0014", "a": "17TH", "b": "GUERRERO", "dir": "W", "offset": 183, "lot": "45x84:3", "year": 1911}
```

A numbered street name is both a street and an avenue in EAS (`08TH` is
Eighth Street and Eighth Avenue), so give it the type the record prints:
`"a": "08TH AVE"`. Any street may carry a trailing EAS type
(`ST`, `AVE`, `BLVD`, `WAY`, …); without one, every type is searched.

It prints only the parcels within 4% of the record's lot area, and for a block
face (`to`) each lot's frontage measured from the block's end on the parcel
shapes, "front 167-206 ft from HYDE" — the offset check done for you. A match
still needs the side of the street the record names and a roll year that fits,
and the tool checks the side too: give the record's `"side": "N"` (its "N
line") on a `dir` or `to` line, or `"quad": "SE"` on a corner, and each
candidate is marked `side ok` or `WRONG SIDE` against its parcel centroid. A
corner line with `quad` and no lot or offset lists only the parcels in that
corner whose roll year fits. **An alteration takes `"built_by"` in place of
`"year"`** — the year before the record, `"built_by": 1908` for a 1909 list —
and passes any roll year up to it: the offset-only and corner-only modes keep
only parcels whose year fits, so an alteration given `year` there can never be
placed on the building it altered. **A line with neither `lot` nor `offset`** —
a block face, a direction, a corner with no quadrant, which is most building
news after 1920 — lists the parcels whose roll year fits; give the record's
storey count as `"stories": 6` and only those within one storey of it are kept
(`<-- storeys` marks an exact match). That is still only two checks, so place
one only where a third agrees: the side of the street, a Planning name, or a
credit already on the page. `--json` prints every entry's candidates with
those checks, the roll year, storeys, lot area, frontage, addresses and page,
for a placement script to apply the rule to instead of re-deriving the
geometry; see [LESSONS.md](LESSONS.md) for why a corner record's lot is the
parcel addressed on both streets, whatever its distance from the crossing.

**An offset is a check in its own right.** "80 feet west of Lyon, 25 by 100"
names the lot whose front begins 80 feet from the corner; measure it on the
`acdm-wktn` shapes by projecting each lot's vertices onto the street line
(DATA-SOURCES.md → sf-parcels). Lots begin on round multiples of 25 feet from
the corner lot; an offset that lands on no lot line is a misprint. **The match is the lot area and the year, not the corner word.** The
record's "55 by 87:6" against a roll `lot_area` of 4,812.5, on a parcel built
the year after the announcement, is an identification; a corner parcel with the
right year and no area check is a guess. Read which side carries the odd
numbers off the addresses it prints — the tool does not name quadrants, because
a centroid gets them wrong. Where the page already credits an architect from
another source, a match is confirmed; where every parcel on the corner was
built later, the record is about a demolished building and stays `unresolved`.
A parcel whose latest roll row is years old has been retired: look for the
parcel that replaced it before calling the corner empty. Write the lot and year
into `resolution.method` with `"by_hand": true`.

### A place in a park, not the parcel

A fact about one named place inside a park — the Beach Chalet, the de Young,
Kezar Stadium — resolves to the park's parcel (Golden Gate Park is all
1700001), but it goes on that place's page, not the parcel's
([REFERENCE.md → Place pages](../REFERENCE.md#place-pages)). Keep
`resolution.apn` as the parcel and set `resolution.path` to the place's
directory; `check.py` accepts a `place.json` there when the place lists the
parcel in `parcels`, or is `part_of` a park whose directory holds the parcel's
page. The parcel page keeps only facts about the land as a whole.

### The judgement half

1. **Check EAS first.** `sf-eas-addresses` in
   [../DATA-SOURCES.md](../DATA-SOURCES.md) is the canonical list of addresses
   that may have a page. No EAS record → not `resolved`, full stop. Note where
   the fact could still live: a surviving building nearby, or the street hub.
2. **Use the source's own check material.** "1311 Alabama, 40x100" against the
   assessor's `lot_area` of 4,000 sq ft is an identification; a bare number is
   an assumption. Put what you checked in `resolution.method` — that sentence is
   the audit trail.
3. **Get the parcel, not just the address.** Join EAS → `parcel_number`, then
   confirm against `sf-parcels` / the assessor roll. Watch for a parcel spanning
   several street numbers (one page, at the lowest number, titled with the
   range) and for condominium APNs (units, not buildings: the fact goes on the building,
   which lists its units). Rules: root
   [AGENTS.md](../AGENTS.md) → "Directory contract".
4. **Set `path`** to where the fact belongs — an existing page, or the page that
   would exist. Step 4 needs to know which.

### The renumbering traps

- **1909 renumbering.** Numbers changed across much of the city and some streets
  were renamed. A pre-1909 number is not today's number until EAS and a
  cross-street check say so. Worked examples:
  [../san-francisco/castro/CORBETT-HEIGHTS.md](../san-francisco/castro/CORBETT-HEIGHTS.md).
- **Mission and Eureka Valley did *not* move in 1909.** Every cross-street check
  run in this corpus resolves to today's number. Check anyway; don't extend the
  finding to other neighborhoods.
- **South Van Ness is the dangerous one.** Howard Street until 1932, and
  **renumbered** when renamed. The offset varies by block face — roughly −1,600
  over 17th–24th but about −1,500 near 13th–16th — so **subtracting a constant
  misplaces buildings by a whole block.** Convert per block face using cross
  streets, or leave it unresolved. The table is in
  [sources/loc-newspapers.md](sources/loc-newspapers.md).
- **Pure renames carry their numbers over:** Lexington Avenue → Lexington
  Street, Army Street → Cesar Chavez, Clara → Ord, Dupont → Grant, H Street →
  Lincoln Way, Montgomery Avenue → Columbus Avenue (1909; a 1910 "Montgomery
  avenue" is Columbus, not Montgomery Street). **The number
  carrying over is not the building surviving.** Four 1903 Dupont Street
  addresses came back with no EAS record at all on Grant Avenue — the block
  faces kept their numbering and lost those particular lots, to the 1903 plague
  clearances and the 1906 fire. Alias the street, then read what EAS says; a
  rename that resolves to nothing is a `rejected` finding, not a bad alias.
- **Streets that no longer exist** (Falcon Street, expunged by the Market Street
  extension) resolve to nothing. `rejected`, with the note saying where the
  story belongs instead.

### Conflicts

A finding that contradicts the assessor's `year_property_built`, or another
source, is **not** a resolution problem. Resolve the address, keep both claims,
and set `conflict` on the finding so step 4 records the disagreement in the
page's `unknowns`. Never adjudicate, never average, never quietly prefer the
newer source.

## 4. Publish it

Here you are a **site agent**: the root [AGENTS.md](../AGENTS.md) and
[shared/AGENTS.md](../shared/AGENTS.md) govern exactly. This section only says
how research feeds them.

**Before either route, ask what the pages already say.**

```bash
python3 research/tools/check.py --overlap research/findings/<id>/<batch>.json
```

It runs two scans. **By wording** — every resolved finding whose text
substantially repeats the historical record, hook or narrative already on its
target page. **By name and date** — every finding crediting a practitioner the
page already credits within two years, from another source. The second exists
because the first compares phrasing and two sources rarely phrase a credit the
same way: volume D–F of the professionals biographies had 20 duplicates caught
by wording and **35 more caught only by name and date**, nearly all of them a
prolific builder's houses already documented one by one by the neighbourhood
survey devoted to that builder. A source organised by architect or builder will
overlap a neighbourhood survey of the same person almost completely, and the
neighbourhood survey usually says more. Two statements
cover the same buildings often enough that a citywide batch will land on parcels
a neighbouring survey has already documented. Read each line and decide *before*
writing: decline the duplicate, or trim it to the part that is new. Doing this
after publication costs a re-render and an entry that may contradict a better
one already on the page.

**Route A — the page exists, or should and it's a handful.** Add each fact to
`data.json` by hand, normally as a `historical_record` entry (`date`, `kind`,
`description`, `source`), and add the source to the page's `sources` array with
the citation label from the dossier. A script that writes pages reads and
writes them through `research/tools/pagejson.py` (`load` / `save`), which keeps
each file's own indent and escaping — pages are written at one space and two,
and a fixed `indent=2` turns one added line into a 700-line diff. Then
regenerate the HTML **in the same commit**:

```bash
python3 scripts/seed_pages.py render <path to the page, street or area>
```

**Seeding pages leaves the neighbours stale.** Every page carries a "nearby
places" list, so a new page changes the HTML of pages nobody edited. The HTML is
generated and gitignored, so `python3 scripts/build_site.py` — which rebuilds
the nearby index and re-renders every page — is the whole fix; run it before
`validate.py`.

**`render` takes a repo-relative path, and a finding's `resolution.path` is
not one.** Findings store the site path — `/san-francisco/nob-hill/...` — and
`render` treats a leading `/` as an absolute filesystem path, so it exits with
`render: no such path` on the *first* bad argument and renders nothing after
it. Strip the slash. To render exactly the pages a batch published:

```bash
python3 - <<'EOF' > /tmp/pages.txt
import json, pathlib
d = json.load(open("research/findings/<id>/<batch>.json"))
seen = []
for f in d["findings"]:
    r = f["resolution"]
    if r.get("status") == "resolved" and r["path"].strip("/") not in seen:
        seen.append(r["path"].strip("/"))
print("\n".join(seen))
EOF
cat /tmp/pages.txt | xargs -n 60 python3 scripts/seed_pages.py render
```

`data.json` is the only file you write; `validate.py` fails if `index.html` is
not exactly what the renderer produces from it. A conflict from step 3 goes in
`unknowns` — a flat list of sentences, rendered on the line that closes the
timeline — stated plainly and left unadjudicated.

**Route B — the source names many buildings with no pages.** Run
`check.py --overlap` first and settle what its *replacement building* scan
lists as `(not seeded yet)`: the roll dates that parcel's building years after
the fact. Frame it as site history if it is worth a page, or decline it — a
page whose only fact is a credit for the building that was there before is
not worth seeding. Then
generate `manifests/<batch>.json` with `resolve_eas.py manifest` (above), and:

```bash
python3 scripts/seed_pages.py seed-list --manifest research/manifests/<file>.json
python3 scripts/build_site.py
python3 scripts/validate.py
```

**A new page stales its neighbours, and `build_site.py` is what fixes that.**
Each page carries a *Same block* list of the buildings around it, so twelve new
pages once left 67 existing pages a line out of date — on streets the run never
touched. The build rebuilds `shared/nearby.json` and then re-renders the whole
city, in that order, so the staleness never reaches a commit. Read the diff of
one displaced neighbour to confirm the only change is its Nearby list.

The seeder only creates pages that don't exist, and it knows nothing about the
source — the facts still have to be added to those pages afterwards. Seeding is
the scaffold, not the research.

**Run `check.py --overlap` again after `seed-list`.** The scan compares findings
against pages on disk, so on this route it saw nothing for every page the run was
about to create — and a seeded page is not blank: it arrives carrying whatever
the citywide surveys already say about that parcel. One batch wrote four
construction dates onto four new pages that already named and dated the same four
buildings from a neighbourhood survey.

Two things bite when adding those facts in bulk:

- **The parcel decides the page, not the path.** A corner building the source
  addresses on both its streets resolves to two paths and has one page; the
  resolver says so in its note. Key the write on the APN and fix the finding's
  `path` to the page the parcel actually has.
- **Render every page you write, and read what `render` reports.** A page it
  counts as *opted out* (`"rendered": false`) took your `data.json` edit and
  will not show it — that page's HTML is hand-maintained, so the fact has to be
  put there by whoever maintains it. A page it counts as *failed* did not get
  the fact either. Neither is silent: `render` prints both, and `validate.py`
  prints the opt-out count on every run.

**Check the neighborhood directory the resolver chose before you seed.** It
files a new page under the area of the nearest published page, which is right
where the site has settled a street and wrong where it hasn't: Van Ness Avenue
had three pages in the whole city, and one corridor came back split across five
directories. On a street that thin, file on the analysis neighborhood the
assessor and EAS give the parcel and say so in `resolution.method`.

### Rules that catch publishers out

- **A page is a designed data page, not an article.** Before writing a sentence,
  name the component that could carry the fact instead. Usually one can.
- **Never name the source in the page body.** "The newsletter says…", "a survey
  records…", "according to the archive" — all wrong. The Sources footer is the
  attribution. The trap is not a deliberate citation but a **hedge carried over
  in your own voice** — *the volume gives no year*, *the survey records it as
  demolished* — which reads on the page as the source talking about itself.
  State the fact ("Since demolished"), or drop the hedge and let
  `date_precision` carry it. `check.py` fails on the phrasing it can recognise;
  grep your own descriptions for the source's noun before you commit. The one documented exception is
  [sources/celebrity-residence-guides.md](sources/celebrity-residence-guides.md),
  whose claims are attributed in the body precisely because they're weak.
- **Facts, not wording.** Re-express; never reproduce the source's sentences or
  their structure.
- **An undated credit is not automatically a decline.** `building.architect`,
  `building.builder` and `building.developer` hold a credit with no year, and a
  page can say who built it without claiming when. Decline only where no spec
  row fits either.
- **Privacy binds at publication too.** Buildings, contractors, architects,
  firms, and historical figures already published with dates. Not residents,
  occupants or owners.
- **Don't restate what a component already shows**, and never open the timeline
  with prose. A dated fact joins the page's one timeline in date order; it never
  opens a second rail.

**Then check that the writes actually landed.**

```bash
python3 research/tools/check.py --landed research/findings/<id>/<batch>.json
```

A page that already names the same practitioner under another spelling makes an
`if not already set` write a no-op, and the finding is marked published anyway.
`--landed` reports every published finding whose page carries neither its
description nor a spec row naming anyone it records. Each one is a decline, or a
description trimmed to the part the page lacked with `publish.note` saying so.

### Mark the findings file in the same commit that edits the pages

Every entry you touched gets `publish.status` set to `"published"` with its PR
number, or `"declined"` with a reason. **An entry left unmarked will be
re-published by the next run**, and telling "not done yet" from "done but
unrecorded" costs a full verification pass. This has happened; see
[LESSONS.md](LESSONS.md).
`check.py` now fails the run if a file has published entries and resolved ones
with no decision recorded. It also fails when two findings headed for a page
resolve to the same parcel under different paths — the corner-lot case, where
the city addresses one building on both its streets and only one of the two
pages will ever exist.

## 5. Check it

Cheap to run, and the only thing standing between a long pipeline and a
confidently wrong encyclopedia. **Audit every entry of a source's first
published batch** — that is when systematic errors are cheapest to catch. After
that, a handful per batch is enough, weighted toward addresses resolved by
inference and anything on a street the dossier flags as renumbered.

1. **The fact on the page matches the finding**, and the finding matches
   `raw.text`. Drift shows up as a date that gained precision it never had, or a
   hedge that got dropped.
2. **The citation resolves.** Open the URL, or confirm the issue/section
   reference is exact enough for a reader to find it. Broken or vague citations
   are the most common real defect.
3. **The address is still right.** Spot-check `resolution.method`, especially on
   renumbered streets.
4. **No people leaked** — residents, occupants or owners in prose, a `hook`, a
   `narrative`, or a permit description. The check runs the other way too:
   **no notable past occupant left behind.** A person a published source
   already covers, plainly no longer there, is a fact the page owes its reader
   — see "Privacy — hard limits" in the root [AGENTS.md](../AGENTS.md).
5. **No source prose leaked** — sentences lifted or lightly paraphrased, or a
   page body naming the archive it came from.
6. **The page still obeys the design contract** — facts in components, prose
   only where it earns its place, `python3 scripts/validate.py` clean.

**Corner placements get a mechanical check too.** `python3
research/tools/corner.py --retest <findings-file>` re-tests every resolved
corner.py placement in a batch against the DPW street centrelines: quadrant
and reach for a corner, side and offset for a line (`offset_ft`,
`direction`), the offset alone for a line that prints no side, reach alone for two streets and no quadrant. Each `DISAGREES` is a placement to
re-read against the page's own record and the parcels at the corner, not an
automatic retraction; `corner.py A B --along DIR` measures the corner's
lots from the node for the re-read. One the re-read confirms comes off the page:
`resolution.status` back to `unresolved` with the reason in its `note`, and
`publish` to `declined` with "Removed from the page on <date>".
It tests only entries carrying `street_name` and `extra.cross_street_name`
(plus `extra.corner_quad` or `extra.side` for more than reach, or
`extra.to_street_name` for a block face, "between Post and Sutter"); anything else
it counts as `no fields`.
**Fill those from the record before reading a re-test as a pass**, and write
them at placement time so the next re-test needs no filling. `offset_ft` is a
number in feet (137.5, not `"137:6"`: keep the print in `offset_as_printed`),
`lot_ft` is `[frontage, depth]`, and street names and types are EAS's
(`OFARRELL`, `02ND` `ST`). Re-read `address_as_written` against `raw.text`
before parsing it: the 1910 `offsets` file had the side word in place of the
direction in all 16 of its placements.

Corrections are an ordinary site edit in the same PR.

## 6. Close the books

A run's real output is a module that tells the truth about where things stand.
Leave all of this true:

- **The findings file** — every entry carries the decision it is owed:
  `resolution` for every entry, `publish` for every resolved one, `coverage`
  filled in even when nothing was found. A source read straight off a web
  page still gets one: `check.py` fails an `open` or `done` source with no
  findings file (#422).
- **The dossier** (`sources/<id>.md`) — the coverage note and the `Verified:`
  line, naming what was read and what wasn't, **and what the run learned.** A
  run that doesn't update its dossier has thrown away most of its value.
- **The register** ([SOURCES.md](SOURCES.md)) — status and coverage phrase, in
  counts, not adjectives.
- **An issue** for what you didn't finish, using
  [templates/issues.md](templates/issues.md). Search open issues for the source
  id first.
- **The findings index** ([findings/INDEX.md](findings/INDEX.md)) — derived
  from the findings files, so it is stale the moment a run writes one.
- **Clean checks**, then a commit on a branch — never `main` — whose message and
  PR body carry the run's counts:

```bash
python3 research/tools/check.py --index    # findings/INDEX.md is derived
python3 research/tools/check.py
python3 scripts/validate.py        # if a page was touched
```

Report the run the same way: **read N, found M, resolved K, published J.** Zero
findings, reported honestly with its coverage recorded, is a completed run.

### The PR body

A PR body opens with the run's headline counts in one line, then a handful of
links to representative pages on the PR's Netlify deploy preview, so a reviewer
can look at what changed instead of reading a 150-file diff. **No table** of
pages created, edited or published per neighborhood: the counts go in the
headline line.

```bash
python3 research/tools/check.py --report research/findings/<id>/<batch>.json --pr <N>
```

That prints the counts and up to six preview links, picked across
neighborhoods with new pages first, ready to paste. Open the PR first so you
have its number, then edit the body. **Link a few pages, never all of them**:
three to six that show the range of the batch (a new page, an architect credit,
a dated event, a stated conflict). Swap in a better example by hand when the
tool's pick is dull. The link shape is
`https://deploy-preview-<N>--knowthisplace.netlify.app<page path>`, where the
page path is the one in `data.json`'s `path`, such as
`/san-francisco/japantown/post-street/2100/`.

**Below the links, say what was added and updated** — most of the body belongs
here. Name the buildings, and what each page gained: a new page, an architect
or builder credit, a dated event, a notable past resident, a corrected date, a
stated conflict. Lead with the facts a reader would stop for. "The 1977 Section
504 sit-in on 50 UN Plaza's page; Julia Morgan credited on four Vallejo Street
houses; three new pages on Macondray Lane" says what the site now knows. "102
facts published" does not.

**What didn't land gets one line**, after that: the unresolved and declined
counts and their largest reason ("28 unresolved, half of them condominiums
waiting on #228"). No list per reason and no list of addresses. The full
account belongs in the findings file's `resolution` fields, the dossier's
coverage note and the follow-up issue. The PR is about the change.

**Anything a human has to decide, follow up or weigh goes in a GitHub alert**,
so a reviewer can find it without reading the whole body. Use one alert per
item, keep each to a sentence or two, and don't use them for anything else:

```markdown
> [!IMPORTANT]
> 1 Florence Street is waiting on #228 for Dixon and Lange's first cottage — decide there which condo parcel carries it.
```

| alert | use it for |
|---|---|
| `[!NOTE]` | a follow-up that's already filed. For example, "the unread 1990s listings are filed as an issue". |
| `[!TIP]` | a suggested next step that no one has to take. For example, "the Paris Block form also covers the rear cottages, which would make a cheap next batch". |
| `[!IMPORTANT]` | a decision the reviewer has to make, or that has to be made before the work can continue: two sources that disagree and need a call, a parcel choice the tool couldn't make, a scope question. |
| `[!WARNING]` | something on a published page that may be wrong and needs checking, such as a fact that may sit on the wrong sibling parcel or a date taken over the assessor's. |
| `[!CAUTION]` | a risk that would be expensive to undo: a name that might be a current resident or owner (rule 3), a licensing or terms-of-use doubt about the source, a change to a source `id`. |

A run with nothing to decide has no alerts. Don't invent one.

---

# A prospecting run

Finding material that carries San Francisco street numbers and that a reader
could not have found by searching that address.

## Judge a source on four things, in this order

1. **Search-invisibility.** Would a reader searching "1311 Alabama Street" ever
   see this? If yes, it is a low-value target no matter how big it is.
2. **Address density.** Does it name street numbers, or only streets,
   neighborhoods and metes-and-bounds? "Between 19th and 20th on the east side
   of Folsom" is not an address. A source that never gives numbers is a context
   source, not a page source.
3. **Datedness.** Can a fact from it be pinned to a year? Undated claims are
   nearly unusable under the evidence bar.
4. **Access and licensing.** Can we get it lawfully and cite it stably?
   Paywalls, login walls and terms forbidding automated access make it a
   `needs-human` lead, not an obstacle to route around.

**Size is not on that list.** Ten thousand pages that yield four addresses is a
good source. A fifth thing decides the ordering in practice: **whether the
source breaks into finishable batches.** One statement is one issue is one run;
a source with no natural batch boundary can be excellent and still unstartable.

## Two gears — picking the wrong one wastes the run

**Triage** — several unverified leads, and you don't yet know which deserve the
effort. Per lead: the four judgements above, one sampled example proving it
carries numbered addresses with dates, and a dated verdict in the **Leads**
table's `triaged` column with its evidence under
[TRIAGE.md](TRIAGE.md). No dossier, no issue.
Rejected leads are struck through in place with the reason, so nobody spends a
run rediscovering them. *Thirteen dossiers written before knowing which three
are worth mining is thirteen sessions spent to learn what three would have told
you.*

**Promotion** — one lead has survived triage, or arrives obviously strong:

1. A dossier at `sources/<id>.md`, from
   [templates/source-dossier.md](templates/source-dossier.md), with a real
   sampled example in it.
2. A row in [SOURCES.md](SOURCES.md) with status `open`, and the lead's row and
   triage note deleted.
3. An issue naming the first batch — or, better, **keep going and mine it in
   the same run.** Promotion and the first batch is a well-sized run.

Pick the `id` lowercase, hyphenated, stable, and descriptive of the source
rather than the project (`cdnc-sf-papers`, not `newspapers-2`). **Ids are
permanent** — changing one breaks every citation that uses it.

## Before you start

Check [SOURCES.md](SOURCES.md) — registered and leads both — and search open
issues for the source id. Don't re-prospect what's already known. Then establish
what the source actually is (publisher, dates, format, where it lives, whether a
stable citation URL exists) and **sample it** before writing anything down. A
lead promoted on a guess wastes the next run.
