#!/bin/bash
# gap 2 after its base grid: up to 4 front rounds toward the rejected points, then the midpoint rounds
. /d/choptuik-gapcount-out/env.sh
cd $SRC
G=$OUT/gap2
valued() { $PY -c "import sys; sys.path.insert(0,'$SRC'); import gap_count as G; k,v,w=G.read('$G/g_grid.jsonl'); print(sum(p in v for p in G.base_points(G.GAPS['2'])))"; }
tune_list() {
  [ -s $G/list.txt ] || return 0
  $PY $OUT/seeds.py $G/list.txt $G/seed.jsonl
  $PY third_zero.py points --grid=$G/seed.jsonl --grid=$G/g_grid.jsonl --list=$G/list.txt --out=$G/g_grid.jsonl \
      --dir=$G/pts --procs=$(cat $OUT/procs) --procs_file=$OUT/procs $TUNE --rho=0.15
  echo "points exit $?"
}
for round in 1 2 3 4; do
  before=$(valued)
  echo "== gap 2 front $round $(date -u +%H:%M:%S)"
  $PY $OUT/gap2_more.py front
  tune_list
  after=$(valued)
  echo "== gap 2 front $round: base points valued $before -> $after"
  [ "$after" -gt "$before" ] || break
done
for round in 1 2 3 4 5 6; do
  $PY gap_count.py cells --dir=$OUT --need=$G
  echo "cells exit $?"
  $PY $OUT/gap2_more.py refine
  [ -s $G/list.txt ] || break
  echo "== gap 2 refine $round: $(wc -l < $G/list.txt) points $(date -u +%H:%M:%S)"
  tune_list
done
echo "== done gap 2 $(date -u +%H:%M:%S)"
