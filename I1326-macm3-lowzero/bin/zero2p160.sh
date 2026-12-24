#!/bin/bash
# usage: zero2p160.sh DIR P: full Newton at M = 5, 160 bits, radius 0.15 then 0.12
for r in 0.15 0.12; do
  "$HOME/Source/out-1326x3/bin/zero.sh" 5 $r "$1/zero_r$r.json" "$2" --prec=160 --num_tol=1e-28 --num_n=26 --max_iters=4
done
