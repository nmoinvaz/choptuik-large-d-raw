#!/bin/bash
# step 2, scan B at M' 96: D_m only (no --both) over the rest of the scan range [0.8, 1.3] x 6.1183 = [4.894, 7.954], so that
# "exactly one sign change" in S4/check 1 is read over the whole range, not only the band. Arguments: OUT_DIR STATE.
O=$1; STATE=$2
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py det $O/step2/scanB_m96.jsonl $STATE 6.9 4.9 7.4 5.4 7.95 5.7 --match=valley --threads=6 --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
