#!/bin/bash
# step 2, scan A at M' 96: D_m and D_out (--both) at the primary prediction (6.1183) and the band's ends (5.9375, 6.3046),
# one process a lam (6 threads each). Arguments: OUT_DIR STATE LAM.
O=$1; STATE=$2; LAM=$3
cd ~/Source/choptuik-i1203/hp
echo "start lam $LAM $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py det $O/step2/scanA_m96.jsonl $STATE $LAM --match=valley --both --threads=6 --hmax=0.05
echo "job rc $? lam $LAM $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
