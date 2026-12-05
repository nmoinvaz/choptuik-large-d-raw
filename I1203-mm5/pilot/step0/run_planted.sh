#!/bin/bash
# step 0: the planted root on the matched layout at the stored D 3.044375 M' 96 state (#1083's criterion 3), then its control
# (--mutate=shift, the planted column moved 1e-6 in lam, must exit 1). Arguments: OUT_DIR STATE.
O=$1; STATE=$2
cd ~/Source/choptuik-i1203/hp
for m in "" "--mutate=shift"; do
  echo "start planted $m $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
  nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py planted $O/planted_m96${m:+_shift}.jsonl $STATE $m --threads=6 --hmax=0.05
  echo "job rc $? planted $m $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
done
