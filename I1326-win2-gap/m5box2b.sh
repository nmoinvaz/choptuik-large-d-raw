#!/bin/bash
# box 2 at M = 5 and xi1 0.10: every base point without a value and the midpoints the count asks for, until none is left
. /d/choptuik-gapcount-out/env.sh
cd $SRC
D=$OUT/m5box2
M5="--M=5 --rho=0.10 --prec=128 --num_tol=1e-24 --num_n=18"
touch $D/g_grid.jsonl
for round in 0 1 2 3 4; do
  $PY gap_count_m5.py need --dir=$OUT --box=2 --out=$D/list.txt
  [ -s $D/list.txt ] || break
  echo "== box 2 round $round: $(wc -l < $D/list.txt) points $(date -u +%H:%M:%S)"
  $PY $OUT/m5box.py seed 2
  $PY third_zero.py points --grid=$D/seed.jsonl --grid=$D/g_grid.jsonl --list=$D/list.txt --out=$D/g_grid.jsonl \
      --dir=$D/pts --procs=$(cat $OUT/procs2) --procs_file=$OUT/procs2 $M5 < /dev/null
  echo "points exit $?"
done
echo "== done box 2 $(date -u +%H:%M:%S)"
