#!/bin/bash
# step 0: D_m at the stored D 3.0444 M' 96 state, lam 6.3 and 6.4, against win2's scan (I1078-win2/scan_m96.jsonl)
O=$1; STATE=$2
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py det $O/xcheck_m96.jsonl $STATE 6.3 6.4 --match=valley --threads=6 --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
