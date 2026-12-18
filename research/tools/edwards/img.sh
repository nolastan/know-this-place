#!/bin/sh
# Print the path of image leaf N of an Edwards volume as a JPEG, converting it
# from the volume's extracted _jp2.zip on first use (the per-page /page/nN.jpg
# endpoint stalls after about 90 requests; the zip downloads in minutes).
# usage: research/tools/edwards/img.sh N   (EDW_DIR defaults to the 1915 corpus)
D=${EDW_DIR:-research/corpora/edwards-abstract/1915}
N=$1
out="$D/jpg/n$N.jpg"
if [ ! -s "$out" ]; then
  mkdir -p "$D/jpg"
  src=$(ls "$D"/jp2/*/*_$(printf %04d "$N").jp2 2>/dev/null | head -1)
  [ -n "$src" ] || { echo "no jp2 for leaf $N under $D/jp2" >&2; exit 1; }
  tmp="$out.$$.tmp.jpg"
  convert "$src" -quality 90 "$tmp" && mv "$tmp" "$out"
fi
echo "$out"
