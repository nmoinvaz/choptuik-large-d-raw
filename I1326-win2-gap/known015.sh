#!/bin/bash
# the known-answer box tuned at xi1 0.15, gap 2's radius: points, the midpoints the two counts ask for, locate
. /d/choptuik-gapcount-out/env.sh
cd $SRC
K=$OUT/known015; mkdir -p $K/pts
$PY gap_count.py list --gap=known --out=$K/list.txt
touch $K/g_grid.jsonl
for round in 0 1 2 3 4 5; do
  [ -s $K/list.txt ] || break
  echo "== round $round: $(wc -l < $K/list.txt) points $(date -u +%H:%M:%S)"
  $PY $OUT/seeds.py $K/list.txt $K/seed.jsonl
  $PY third_zero.py points --grid=$K/seed.jsonl --grid=$K/g_grid.jsonl --list=$K/list.txt --out=$K/g_grid.jsonl \
      --dir=$K/pts --procs=$(cat $OUT/procs) $TUNE --rho=0.15
  echo "points exit $?"
  $PY gap_count.py known --dir=$K --need=$K/need.txt
  $PY -c "import json
done={(round(float(r['A']),9),round(float(r['w']),9)) for r in map(json.loads,open('$K/g_grid.jsonl'))}
new=[l for l in open('$K/need.txt') if tuple(round(float(x),9) for x in l.split(',')) not in done]
open('$K/list.txt','w').writelines(new)"
done
FROM=$($PY -c "import json
r=[json.loads(l) for l in open('$K/g_grid.jsonl')]
r=[x for x in r if x['status']=='converged']
print(min(r,key=lambda x:(float(x['A'])-3.7706)**2+4*(float(x['w'])-1.1286)**2)['file'].replace(chr(92),'/'))")
for rho in 0.15 0.12; do
  echo "== locate rho $rho from $FROM $(date -u +%H:%M:%S)"
  $PY third_zero.py locate --start=3.77,1.125 --from=$FROM --dir=$K/locate_r$rho --iters=12 --rho=$rho $TUNE < /dev/null
  echo "exit $?"
done
echo "== done $(date -u +%H:%M:%S)"
