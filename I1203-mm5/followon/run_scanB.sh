#!/bin/bash
# scan B at M' 96: D_m only at the given lam. Arguments: PARAMS OUT_DIR LAM [LAM ...]. Env THREADS (default 6).
. $1; O=$2; shift 2; THREADS=${THREADS:-6}
STATE=$(bash $(dirname $0)/state_of.sh $O 96)
mkdir -p $O/step2
cd ~/Source/choptuik-i1203/hp
echo "start $* $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py det $O/step2/scanB_m96.jsonl $STATE "$@" --match=valley --threads=$THREADS --hmax=0.05
echo "job rc $? $* $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
