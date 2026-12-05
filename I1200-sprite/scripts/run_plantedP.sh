#!/bin/sh
# Amendment 4 of PROTOCOL.md: planted identification with P at fixed p (0.1, 0.15), three windows, error model C; one process, nice 10
cd /home/sprite/out1200
for w in 0.05 0.1 0.2; do
  for p in 0.1 0.15; do
    nice -n 10 /home/sprite/venv/bin/python -I scripts/part2.py plantedP --window $w --errmodel C --p $p --nreal 100 \
      --out results/p2/plantedP_${w}_p${p}.json > results/p2/plantedP_${w}_p${p}.log 2>&1
  done
done
