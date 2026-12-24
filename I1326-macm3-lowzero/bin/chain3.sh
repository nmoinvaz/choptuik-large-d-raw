#!/bin/bash
# M = 3 continuation at radius 0.15 from the Surface count's point (6.05, 0.5) to the new zero
. "$HOME/Source/out-1326x3/bin/env.sh"
prev=$OUT/seed/p6.050000_0.500000.json
for pt in 6.15,0.5 6.25,0.5 6.35,0.5 6.45,0.5 6.55,0.5 6.65,0.5 6.75,0.5 6.85,0.5 6.95,0.5 7.012253155,0.502467316; do
  A=${pt%,*} w=${pt#*,}
  out=$OUT/m3new/c${A}_${w}.json
  "$OUT/bin/tune.sh" "$out" "$A" "$w" "$prev" 3 0.15 --h_lin=1e30 || { echo "stop at $pt"; exit 1; }
  prev=$out
done
