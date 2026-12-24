#!/bin/bash
. /d/choptuik-gapcount-out/env.sh
cd $SRC
for rho in 0.12 0.15; do
  echo "== third_zero rho $rho $(date -u +%H:%M:%S)"
  $PY third_zero.py points --grid=$REF/c_grid.jsonl --list=$OUT/pilot/list.txt --out=$OUT/pilot/tz_r$rho.jsonl \
      --dir=$OUT/pilot/tz_r$rho.pts --procs=6 --max_move=0.05 --rho=$rho $TUNE
  echo "exit $?"
done
for r1 in 0.2 0.17; do
  echo "== argcount r1 $r1 $(date -u +%H:%M:%S)"
  $PY $OUT/pilot_argcount.py $r1 $OUT/pilot/ac_r$r1.jsonl
  echo "exit $?"
done
echo "== done $(date -u +%H:%M:%S)"
