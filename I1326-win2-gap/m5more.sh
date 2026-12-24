#!/bin/bash
# box $1 at M = 5: every base point without a value and the midpoints the count asks for, until none is left
. /d/choptuik-gapcount-out/env.sh
cd $SRC
D=$OUT/m5box$1
M5="--M=5 --rho=0.12 --prec=128 --num_tol=1e-24 --num_n=18"
touch $D/g_grid.jsonl
for round in 0 1 2 3 4; do
  $PY gap_count_m5.py need --dir=$OUT --box=$1 --out=$D/list.txt
  [ -s $D/list.txt ] || break
  echo "== box $1 round $round: $(wc -l < $D/list.txt) points $(date -u +%H:%M:%S)"
  $PY $OUT/m5box.py seed $1
  $PY third_zero.py points --grid=$D/seed.jsonl --grid=$D/g_grid.jsonl --list=$D/list.txt --out=$D/g_grid.jsonl \
      --dir=$D/pts --procs=$(cat $OUT/procs$1) --procs_file=$OUT/procs$1 $M5 < /dev/null
  echo "points exit $?"
done
echo "== done box $1 more $(date -u +%H:%M:%S)"
