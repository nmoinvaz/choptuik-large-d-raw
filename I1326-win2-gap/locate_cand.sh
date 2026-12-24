#!/bin/bash
# locate the zero of gap 2's winding cell A 5.675-5.700, w 1.650-1.6625 at xi1 0.15 and 0.12 (M = 3)
. /d/choptuik-gapcount-out/env.sh
cd $SRC
f=$($PY -c "import gap_count as G
k,v,_=G.read('$OUT/gap2/g_grid.jsonl')
print(k[min(v,key=lambda q:((q[0]-5.6875)/0.1)**2+((q[1]-1.65625)/0.05)**2)]['file'].replace(chr(92),'/'))")
for rho in 0.15 0.12; do
  echo "== locate rho $rho from $f $(date -u +%H:%M:%S)"
  $PY third_zero.py locate --start=5.6875,1.65625 --from=$f --dir=$OUT/gap2/zero_5.687500_1.656250_r$rho --iters=14 \
      --hA=2e-3 --hw=1e-3 --rho=$rho $TUNE < /dev/null
  echo "exit $?"
done
echo "== done $(date -u +%H:%M:%S)"
