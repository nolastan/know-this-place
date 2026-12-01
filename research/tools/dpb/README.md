# Daily Pacific Builder, 1907–1908 contract paragraphs

The pipeline the 16–31 October 1908 run (`findings/daily-pacific-builder/1908-oct-late.json`)
used, kept so the next run starts from it instead of rebuilding it. Run from the
repository root; RUN is a scratch directory.

1. **Read.** Parallel readers transcribe the page images to JSON lines with
   [BRIEF.md](BRIEF.md) (one working directory and output file each).
2. `parse.py RUN out-*.jsonl`: merge corrections, fill "on above" sub-contracts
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
