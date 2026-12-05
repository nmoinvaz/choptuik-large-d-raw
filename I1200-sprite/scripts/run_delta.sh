#!/bin/sh
# #1200 step 3: Delta(D) smooth or kinked; D_c fixed at the g step-4 value; planted first, then real; error model C primary, R and S as sensitivity
cd /home/sprite/out1200
DC=3.0431231
for w in 3.05 3.0625 3.075 3.1 3.125; do
  nice -n 10 /home/sprite/venv/bin/python -I scripts/part1.py planted_delta --window $w --errmodel C --Dc $DC --nreal 60 --nsmooth 200 --out results/p1/planted_delta_$w.json > results/p1/planted_delta_$w.log 2>&1
done
for m in C R S; do
  nice -n 10 /home/sprite/venv/bin/python -I scripts/part1.py real_delta --windows 3.05,3.0625,3.075,3.1,3.125 --errmodel $m --Dc $DC --out results/p1/real_delta_$m.json > results/p1/real_delta_$m.log 2>&1
done
