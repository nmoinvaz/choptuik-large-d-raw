#!/bin/sh
# planted-truth identification runs of Part 2, five windows, error model C; 1 process
cd /home/sprite/out1200
for w in 0.05 0.1 0.2 0.4 0.7; do
  nice -n 10 /home/sprite/venv/bin/python -I scripts/part2.py planted --window $w --errmodel C --nreal 100 --out results/p2/planted_${w}_C.json > results/p2/planted_${w}_C.log 2>&1
done
