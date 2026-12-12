# Daily Pacific Builder, 1907–1910 contract paragraphs

A pipeline for the 1907–1910 contract paragraphs, rebuilt on `corner.py` by a
cloud run that had no access to the scripts the dossier names, and kept so a
session without them starts here. It was checked by reading 25 September – 31
October 1908 a second time: over 660 contracts it never put one on a different
parcel from the published batches. Run from the
repository root; RUN is a scratch directory. Set `DPB_YEAR` (default 1908)
and `DPB_VOL` (the Internet Archive item, default the autumn-1908 reel) for
`parse.py` and `place.py`: the year sets the roll window (new work YEAR-1 to
YEAR+3, an alteration standing by YEAR), and from 1910 a printed number is
taken as today's number where the roll year fits, since the 1909 renumbering
is behind it. BRIEF.md is written for 1908; for another reel give the reader
the item id, the year and the contract-number range in the prompt.
For the 1911 reel (`dailypacificbuil1911fwdo`) the brief held unchanged: the
list is on the leaf after each front page, numbering restarts at 1 in January,
and eight readers of about six issues each read two months in under seven
minutes. `final.py` credits a builder only from a contract for the whole
building ("all work", "most of the work", or a storeyed building), never from a
trade contract.

1. **Read.** Parallel readers transcribe the page images to JSON lines with
   [BRIEF.md](BRIEF.md) (one working directory and output file each).
2. `parse.py RUN out-*.jsonl`: key rows by leaf and printed number (the 1910
   reel prints the same number twice within a month), merge corrections onto
   the latest earlier row with that number, fill "on above" sub-contracts
   from the paragraph before, parse each location into a `corner.py --batch`
   line (writes `RUN/rows.json`, `RUN/batch.jsonl`). Street aliases (1909
   letter streets, Dupont, Point Lobos, Devisadero, Army …) are in `RENAME`.
3. `corner.py --batch` on chunks of about 230 lines in parallel, `--json`,
   concatenated into `RUN/corner.json`; `numbers.py RUN` for printed numbers.
4. `place.py RUN BATCH OUT.json`: the acceptance rule (one parcel; offset,
   side and centreline all agree; roll year 1907–1911 for new work, by 1908 for
   an alteration; a lot area within 4% where one is printed; a corner with no
   lot only on the lot addressed on both streets with the storeys exact).
5. `final.py OUT.json [unresolve.json]`: held facts, credits.
6. Paths for parcels with no page: run `resolve_eas.py apply` on a throwaway
   file of each parcel's lowest EAS address and copy `path`/`eas_address` back;
   then `resolve_eas.py manifest`, `check.py --held`, `seed-list`,
   `check.py --overlap` (decline repeats by hand), `publish.py`, `render`,
   `--landed`, `corner.py --retest`.

**Another source on the same engine.** The Edwards Abstract's 1906
contracts run on these tools (`research/tools/edwards/`): `place.py` takes
`DPB_SOURCE` and `DPB_TITLE`, `publish.py` takes `DPB_SID` (a format string
over `{date}` and `{leaf}`, e.g. `edwards-abstract-1906-n{leaf}`), `DPB_TITLE`
and `DPB_COLL`. A reader may give `dated` (the contract's own date) in place
of `filed`. `parse.py` reads the 1906 forms ("68-9 by 77-6", "112-6 on
Mission by 125 on 22nd", "3d", diagonal lot letters, "S E cor", "lot on",
"at 1314 Harrison") and turns Howard south of 13th into South Van Ness by
geometry only. `publish.py` groups a finding under `extra._group_date` where
set, so `edwards/fold.py` can fold a building's trade contracts into one entry.
