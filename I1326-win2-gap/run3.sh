#!/bin/bash
# gap 2's last rounds before the time cap: the midpoints at A <= 6.05 only
. /d/choptuik-gapcount-out/env.sh
cd $SRC
G=$OUT/gap2
for round in 1 2 3 4 5; do
  $PY $OUT/gap2_more.py low
  [ -s $G/list.txt ] || break
  echo "== gap 2 low $round: $(wc -l < $G/list.txt) points $(date -u +%H:%M:%S)"
  $PY $OUT/seeds.py $G/list.txt $G/seed.jsonl
  $PY third_zero.py points --grid=$G/seed.jsonl --grid=$G/g_grid.jsonl --list=$G/list.txt --out=$G/g_grid.jsonl \
      --dir=$G/pts --procs=$(cat $OUT/procs) --procs_file=$OUT/procs $TUNE --rho=0.15 < /dev/null
  echo "points exit $?"
done
echo "== done gap 2 $(date -u +%H:%M:%S)"
