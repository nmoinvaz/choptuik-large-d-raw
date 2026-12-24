#!/bin/bash
# refine the known-answer box: tune the midpoints its two counts ask for, until none is new
. /d/choptuik-gapcount-out/env.sh
cd $SRC
K=$OUT/known
for round in 0 1 2 3 4; do
  $PY gap_count.py known --dir=$K --need=$K/need.txt
  $PY -c "import json
done={(round(float(r['A']),9),round(float(r['w']),9)) for r in map(json.loads,open('$K/g_grid.jsonl'))}
new=[l for l in open('$K/need.txt') if tuple(round(float(x),9) for x in l.split(',')) not in done]
open('$K/list.txt','w').writelines(new)"
  [ -s $K/list.txt ] || break
  echo "== round $round: $(wc -l < $K/list.txt) midpoints $(date -u +%H:%M:%S)"
  $PY $OUT/seeds.py $K/list.txt $K/seed.jsonl
  $PY third_zero.py points --grid=$K/seed.jsonl --grid=$K/g_grid.jsonl --list=$K/list.txt --out=$K/g_grid.jsonl --dir=$K/pts --procs=$(cat $OUT/procs) $TUNE
  echo "points exit $?"
done
echo "== done $(date -u +%H:%M:%S)"
