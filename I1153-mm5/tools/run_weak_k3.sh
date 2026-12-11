#!/bin/bash
# order (k3): weak_dir.py on three stored M 320 states, one lane, hard stop at DEADLINE (epoch seconds)
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
DEADLINE=$1
cd $HP_REPO/hp/i1153 || exit 2
for n in nh3115r_D3.0115_M320 nh3150r_D3.0150_M320 mqfr_D3.0200_M320; do
  left=$(( DEADLINE - $(date +%s) ))
  [ $left -lt 600 ] && { echo "$(date -u +%T) $n skipped (cap)" >> $R/out/weak/run_k3.log; continue; }
  nice -n 5 timeout $left $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $R/states/$n.npz $R/out/weak/k3_$n.json --w 8 --threads 14 > $R/out/weak/k3_$n.log 2>&1
  st=$?; echo "$(date -u +%T) $n exit $st" >> $R/out/weak/run_k3.log
done
