#!/bin/bash
# usage: zero2.sh DIR P: full Newton at M = 5 from P, radius 0.15 then 0.12
for r in 0.15 0.12; do
  "$HOME/Source/out-1326x3/bin/zero.sh" 5 $r "$1/zero_r$r.json" "$2" --prec=128 --num_tol=1e-22 --num_n=20 --max_iters=5
done
