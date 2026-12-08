#!/bin/bash
# Grade the #1231 lifts against hp/data/delta_all.csv (criteria.md), run the controls, the mutations and the independent
# re-grade. From this folder:
#   bash run_compare.sh <raw repo with history> <raw commit> <delta_all.csv> <out dir>
# e.g. git -C ~/Source/choptuik-large-d show b160eb04:hp/data/delta_all.csv > /tmp/delta_all.csv; bash run_compare.sh ~/Source/raw-i1177-pub 594c4de3d /tmp/delta_all.csv .
set -u
RAW=$1; COMMIT=$2; TABLE=$3; OUT=$4
SRC=$(mktemp -d); HERE=$(cd "$(dirname "$0")" && pwd)
git -C "$RAW" archive "$COMMIT" I1231-dh170 I1231-dh370 I1231-macm3 I1231-mm5 | tar -x -C "$SRC"
echo "raw commit $COMMIT extracted to $SRC; python $(python3 -V 2>&1)" > "$OUT/run_compare.txt"
python3 -B -I "$HERE/compare_lifts.py" --table "$TABLE" --raw "$SRC" --out "$OUT" > /dev/null; echo "grader rc $?" >> "$OUT/run_compare.txt"
for m in err1e9 nofloor; do
  python3 -B -I "$HERE/compare_lifts.py" --table "$TABLE" --raw "$SRC" --out "$OUT" --mutate=$m > /dev/null
  echo "mutation $m rc $? (1 = its control fired)" >> "$OUT/run_compare.txt"
done
python3 -B -I "$HERE/check_independent.py" --table "$TABLE" --raw "$SRC" --compare "$OUT/compare.csv" > "$OUT/indep.txt"; echo "independent rc $?" >> "$OUT/run_compare.txt"
python3 -B -I "$HERE/check_independent.py" --table "$TABLE" --raw "$SRC" --compare "$OUT/compare.csv" --mutate=droplo > "$OUT/indep_mutate_droplo.txt"
echo "independent mutation droplo rc $? (1 = it disagrees, as it must)" >> "$OUT/run_compare.txt"
