#!/bin/bash
# tune a line of hard points at another radius, each from its own xi1 0.12 record: probe.sh RHO
. /d/choptuik-gapcount-out/env.sh
export TUNE
for a in "6.450000_1.400000" "6.550000_1.400000" "6.650000_1.400000" "6.750000_1.400000" "6.850000_1.400000" "7.050000_1.400000" "6.450000_2.100000" "6.650000_2.200000"; do
  f=$(ls $OUT/gap2_r012/pts/p${a}_*.json 2>/dev/null | tail -1)
  [ -n "$f" ] && echo "$f"
done | xargs -P 2 -I{} bash $OUT/diag_tune.sh {} r$1 --rho=0.$1 --tol=1e-9
