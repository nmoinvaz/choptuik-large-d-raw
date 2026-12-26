#!/bin/bash
cd ~/wleandiag/lean
for m in phase direction tau cr real contract alt decay ode; do
  nice -n 10 ~/venv/bin/python review/check_leandiag.py --mutate=$m > ~/outleandiag/out/check_$m.log 2>&1
  echo "$m exit $?" >> ~/outleandiag/out/mut_summary.txt
done
