#!/bin/sh
# planted-truth runs of the g kink test, five windows (PROTOCOL.md, Amendment 1); 3 processes
cd /home/sprite/out1200
for w in 3.05 3.0625 3.075 3.1 3.125; do
  nice -n 10 /home/sprite/venv/bin/python -I scripts/part1.py planted_g --window $w --nreal 100 --nsmooth 300 --procs 3 --out results/p1/planted_g_$w.json > results/p1/planted_g_$w.log 2>&1
done
