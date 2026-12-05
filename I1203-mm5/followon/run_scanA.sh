#!/bin/bash
# scan A at M' 96: D_m and D_out (--both) at one lam (a job a lam). Arguments: PARAMS OUT_DIR LAM. Env THREADS (default 6).
. $1; O=$2; LAM=$3; THREADS=${THREADS:-6}
STATE=$(bash $(dirname $0)/state_of.sh $O 96)
mkdir -p $O/step2
cd ~/Source/choptuik-i1203/hp
echo "start lam $LAM $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py det $O/step2/scanA_m96.jsonl $STATE $LAM --match=valley --both --threads=$THREADS --hmax=0.05
echo "job rc $? lam $LAM $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
