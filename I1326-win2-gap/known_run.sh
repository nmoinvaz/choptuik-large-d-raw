#!/bin/bash
# the known answer: the box around the second zero (base grid KNOWN of gap_count.py), then locate at two radii
. /d/choptuik-gapcount-out/env.sh
cd $SRC
K=$OUT/known; mkdir -p $K/pts
$PY gap_count.py list --gap=known --out=$K/list.txt
$PY $OUT/seeds.py $K/list.txt $K/seed.jsonl
touch $K/g_grid.jsonl
echo "== points $(date -u +%H:%M:%S)"
$PY third_zero.py points --grid=$K/seed.jsonl --grid=$K/g_grid.jsonl --list=$K/list.txt --out=$K/g_grid.jsonl --dir=$K/pts --procs=$(cat $OUT/procs) $TUNE
echo "exit $?"
for rho in 0.12 0.10; do
  FROM=$($PY -c "import json,sys
r=[json.loads(l) for l in open('$K/g_grid.jsonl')]
r=[x for x in r if x['status']=='converged']
print(min(r,key=lambda x:(float(x['A'])-3.7706)**2+4*(float(x['w'])-1.1286)**2)['file'].replace(chr(92),'/'))")
  echo "== locate rho $rho from $FROM $(date -u +%H:%M:%S)"
  $PY third_zero.py locate --start=3.77,1.125 --from=$FROM --dir=$K/locate_r$rho --iters=12 --rho=$rho $TUNE
  echo "exit $?"
done
echo "== done $(date -u +%H:%M:%S)"
