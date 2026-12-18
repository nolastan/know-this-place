#!/bin/sh
# The 1915 volume from the readers' files to a shaped findings file.
# usage (from the repository root): research/tools/edwards/run-1915.sh RUN_DIR OUT.json READER_FILES...
# Then: edwards/repeats.py OUT.json; publish-1915.py publish RUN_DIR OUT.json PR
set -e
RUN=$1; OUT=$2; shift 2
T=research/tools
python3 $T/edwards/prep-1915.py "$RUN" "$@"
DPB_YEAR=1915 python3 $T/dpb/parse.py "$RUN" "$RUN/all.jsonl" > "$RUN/parse.log" 2>&1
rm -f "$RUN"/chunk-*
split -n l/4 -d "$RUN/batch.jsonl" "$RUN/chunk-"
for c in "$RUN"/chunk-0?; do python3 $T/corner.py --batch "$c" --json > "$c.json" & done
wait
python3 - "$RUN" <<'PY'
import json, sys, glob
run = sys.argv[1]
out = []
for p in sorted(glob.glob(f"{run}/chunk-0?.json")):
    out += json.load(open(p))
json.dump(out, open(f"{run}/corner.json", "w"))
print(len(out), "corner results")
PY
python3 $T/dpb/numbers.py "$RUN" > /dev/null
DPB_YEAR=1915 DPB_VOL=mccords-edwards-abstract-from-records_1915-01-04_no-7427-no-7129 \
  DPB_SOURCE=edwards-abstract DPB_TITLE="McCord's Edwards Abstract from Records" \
  python3 $T/dpb/place.py "$RUN" edwards-1915 "$OUT"
python3 $T/edwards/publish-1915.py shape "$RUN" "$OUT"
