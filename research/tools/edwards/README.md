# Edwards Abstract, the 1906-07 item

The steps of the 1906 and 1907 runs (batches `edwards-1906`, `edwards-1907`), on top of
[`../dpb/`](../dpb/README.md). RUN is a scratch directory.

1. Find the contract leaves: the item's `hocr_searchtext.txt.gz` and
   `hocr_pageindex.json.gz`; hOCR page i is image n(i-1). Write each leaf's OCR
   from the heading on as a hint file for the readers.
2. Read with [BRIEF-1906.md](BRIEF-1906.md) (and [BRIEF-1907.md](BRIEF-1907.md) for 1907), one reader per ~15–20 leaves; `mkdir` each reader's directory first. Image n is the hOCR page index − 1.
3. `clean.py RUN/all.jsonl out/*.jsonl` — owners kept only for firms and
   institutions, reprints/cancellations/withdrawals dropped (edit `DROP`).
4. `DPB_YEAR=1906 ../dpb/parse.py RUN RUN/all.jsonl`, `corner.py --batch` in
   chunks with `--json` into `RUN/corner.json`, `../dpb/numbers.py RUN`.
5. `DPB_YEAR=1906 DPB_VOL=<item> DPB_SOURCE=edwards-abstract DPB_TITLE="McCord's
   Edwards Abstract from Records" ../dpb/place.py RUN edwards-1906 OUT.json`,
   then `../dpb/final.py OUT.json`.
6. Paths and seeding as in `../dpb/README.md` step 6.
7. `repeats.py OUT.json` (the Call's 1906 list), `fold.py OUT.json`, then
   `DPB_SID="edwards-abstract-1906-n{leaf}" DPB_TITLE="McCord's Edwards Abstract from Records" DPB_COLL="McCord's Edwards Abstract from Records, 1906-07 volume, San Francisco Public Library (Internet Archive)" ../dpb/publish.py OUT.json PR`
   (the collection label is the one the pages already carry; a different one splits the source list).
8. Named buildings that stood through the fire are placed by hand, by name,
   on the page that documents them.

# The 1914-and-later volumes: contracts and Board of Public Works permits

Rebuilt for the 1917 run (batch `edwards-1917`), when the 1914–1916 runs'
scripts lived outside the repository; the 1915 supplement's own scripts,
committed the same day, are the second pipeline below. Either serves 1918. RUN is a scratch directory under
`research/corpora/edwards-abstract/<year>/`.

1. Download the item's `_jp2.zip` (ten parallel `curl -r` ranges; see
   LESSONS), convert leaf k to `img/n(k-1).jpg`, and fetch
   `hocr_searchtext.txt.gz` + `hocr_pageindex.json.gz`.
2. `mk_assign.py CORPUS_DIR 12` — the list leaves from the OCR and twelve reader
   ranges (`assign.json`).
3. Readers on [BRIEF-1917.md](BRIEF-1917.md) with [crop.py](crop.py), each with
   its own WORK directory and output file; about ten minutes each, run six at
   a time. Afterwards check every leaf's lines are in one file and inside that
   reader's range.
4. `vol.py merge RUN out/r*.jsonl` (privacy filter, misprinted years, printed
   corrections set aside in `RUN/corrections.jsonl` to apply by hand in
   `RUN/all.jsonl`), then `DPB_YEAR=<y> ../dpb/parse.py RUN RUN/all.jsonl`,
   `corner.py --batch` on eight chunks in parallel into `RUN/corner.json`,
   `../dpb/numbers.py RUN`, and `../dpb/place.py` with the `DPB_*` variables
   of the 1906 steps above.
5. `vol.py finish OUT.json RUN` — permits and contracts told apart, the
   $2,000 street-number alteration rule, held facts, repeats of what the page
   already carries; then review `RUN/plan.json` by eye (owners, wording).
6. `vol.py publish OUT.json RUN PR`, render the pages, `corner.py --retest`
   (retract what disagrees), copy OUT.json to `research/findings/edwards-abstract/`.
## The 1915 volume (and the volumes after it)

Batch `edwards-1915s` (published as a supplement to `edwards-1915`, which
another run read in parallel with tools kept outside the repository). The scan's OCR is readable, the item is bound in reverse
date order, and each issue prints both the Recorder's building contracts and
the Board of Public Works' permits. RUN is a scratch directory.

1. Download the item's `hocr_pageindex.json.gz`, `hocr_searchtext.txt.gz` and
   `_jp2.zip` into `research/corpora/edwards-abstract/1915/` (gitignored);
   unzip the zip to `jp2/`. `img.sh N` converts leaf N to a JPEG on demand.
2. `leaves.py CORPUS RUN`: each leaf's running-head date, mastheads, and the
   leaves with a contract or permit heading, as OCR hint files.
3. Read with [BRIEF-1915.md](BRIEF-1915.md): split the volume at mastheads
   into ranges of ~18 hint leaves, one reader each, every reader's directory
   made first.
4. Put this run's hand decisions on readers' lines in `fixes-1915.json`
   (drop / no_contractor / no_names, keyed leaf:item; `_withhold`, `_by_name`,
   `_condo_pages` keyed by finding id or APN), then
   `run-1915.sh RUN OUT.json out/r*.jsonl` (prep, parse, `corner.py` in four
   parallel chunks, numbers, `place.py`, `publish-1915.py shape`).
5. `publish-1915.py hand OUT.json`, `repeats.py OUT.json`,
   `publish-1915.py near OUT.json`, then `publish-1915.py publish RUN OUT.json PR`.
6. `check.py --landed`, `--held pages` (anything of this batch it lists is a
   condominium page the placer missed: add it to `_condo_pages`),
   `corner.py --retest`, `build_site.py`, `validate.py`.

For another year: copy `prep-1915.py`, `publish-1915.py` (its `ITEM` and
`VOL`), `run-1915.sh` (`DPB_YEAR`, the item id) and `fixes-1915.json`.
