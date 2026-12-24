#!/bin/bash
# tune box $1 at M = 5 with the numerics of dh370's grid, then the midpoints the count asks for
. /d/choptuik-gapcount-out/env.sh
cd $SRC
D=$OUT/m5box$1
M5="--M=5 --rho=0.12 --prec=128 --num_tol=1e-24 --num_n=18"
touch $D/g_grid.jsonl
$PY $OUT/m5box.py list $1
for round in 0 1 2 3; do
  [ -s $D/list.txt ] || break
  echo "== box $1 round $round: $(wc -l < $D/list.txt) points $(date -u +%H:%M:%S)"
  $PY $OUT/m5box.py seed $1
  $PY third_zero.py points --grid=$D/seed.jsonl --grid=$D/g_grid.jsonl --list=$D/list.txt --out=$D/g_grid.jsonl \
      --dir=$D/pts --procs=$(cat $OUT/procs$1) --procs_file=$OUT/procs$1 $M5 < /dev/null
  echo "points exit $?"
  $PY $OUT/m5box.py need $1
done
$PY $OUT/m5box.py count $1
echo "count exit $?"
echo "== done box $1 $(date -u +%H:%M:%S)"
