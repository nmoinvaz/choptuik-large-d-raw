#!/bin/bash
# usage: run_more.sh "k:y0 k:y0 ..."
source ~/venv/bin/activate
for kv in $1; do
  k=${kv%%:*}; y0=${kv##*:}
  ZA_REL=0.003 CN=30 nice -n 10 python3 -u ~/wac78/solver/matter/fluid_css_hunter.py ~/outac78/hB/B 0 $y0 0.012 0.004 $k
done
