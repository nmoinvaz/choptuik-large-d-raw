#!/bin/bash
cd ~/wac25 && source ~/venv/bin/activate
for d in 3 4 4.5 5 6 6.5; do
  echo "== winding count, d=$d, 30 digits N=80"
  nice -n 10 python solver/harmony/magnetism/wavemap_ss.py 30 80 --d=$d --wind --only=f1 | grep -E "winding|FAILED" 
  echo "exit ${PIPESTATUS[0]}"
done
