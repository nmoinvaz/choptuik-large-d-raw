#!/bin/bash
# #1221: every command of REPORT.md in order, in a fresh directory, then a diff against the stored outputs.
#   bash run_all.sh RAW WORKTREE OUTDIR_STORED
set -e
RAW=$1; WT=$2; STORED=$3
TMP=$(mktemp -d /tmp/run1221_XXXX)
cp "$STORED"/{extract_tail.py,tailfit.py,real.py,controls.py,tables.py} "$TMP"/
cd "$TMP"
PY=~/venv/bin/python
nice -n 10 $PY -I extract_tail.py "$RAW" tail_rows.csv extract_split.txt > /dev/null
(cd "$WT/hp" && nice -n 10 $PY i1087/predict.py "$RAW/I1098-mac-a/ladder_records" --targets=206,196,187.5,179.5,150 --seeds=40 --out="$TMP/predict_E" > "$TMP/predict_E.log" 2>&1)
nice -n 10 $PY -I tailfit.py planted planted_1221.json --seeds=40 > /dev/null 2>&1
nice -n 10 $PY -I real.py "$WT" predict_E.csv planted_1221.json real_1221.json > /dev/null
nice -n 10 $PY -I controls.py "$WT" planted_1221.json controls_1221.json > /dev/null
$PY -I tables.py > tables_1221.md
for f in tail_rows.csv extract_split.txt predict_E.csv planted_1221.json real_1221.json controls_1221.json tables_1221.md; do
  if cmp -s "$f" "$STORED/$f"; then echo "same  $f"; else echo "DIFF  $f"; fi
done
echo "fresh outputs in $TMP"
