#!/bin/bash
# the count of one gap: tune the base grid, then the midpoints the cells ask for, until none is new. usage: run_count.sh 1|2
# gap 2 runs at xi1 0.15 (EXTRA); the others at 0.12
. /d/choptuik-gapcount-out/env.sh
EXTRA=""; [ "$1" = 2 ] && EXTRA=--rho=0.15
cd $SRC
G=$OUT/gap$1; mkdir -p $G/pts
$PY gap_count.py list --gap=$1 --out=$G/list.txt
touch $G/g_grid.jsonl
for round in 0 1 2 3 4 5 6; do
  echo "== gap $1 round $round: $(wc -l < $G/list.txt) points $(date -u +%H:%M:%S)"
  $PY $OUT/seeds.py $G/list.txt $G/seed.jsonl
  $PY third_zero.py points --grid=$G/seed.jsonl --grid=$G/g_grid.jsonl --list=$G/list.txt --out=$G/g_grid.jsonl \
      --dir=$G/pts --procs=$(cat $OUT/procs) --procs_file=$OUT/procs $TUNE $EXTRA
  echo "points exit $?"
  $PY gap_count.py cells --dir=$OUT --need=$G
  echo "cells exit $?"
  $PY -c "import json
done={(round(float(r['A']),9),round(float(r['w']),9)) for r in map(json.loads,open('$G/g_grid.jsonl'))}
new=[l for l in open('$G/need$1.txt') if tuple(round(float(x),9) for x in l.split(',')) not in done]
open('$G/list.txt','w').writelines(new)"
  [ -s $G/list.txt ] || break
done
echo "== done gap $1 $(date -u +%H:%M:%S)"
