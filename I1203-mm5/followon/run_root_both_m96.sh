#!/bin/bash
# check 5 of the acceptance: D_m's and D_out's roots at M' 96 by find_lam from lam0 = D_m's root, where D_out passes the gate in scan A.
# Arguments: PARAMS OUT_DIR LAM0. Env THREADS. Writes step2/root_both_m96.jsonl (kind root, which m and out).
. $1; O=$2; LAM0=$3; THREADS=${THREADS:-6}
STATE=$(bash $(dirname $0)/state_of.sh $O 96)
cd ~/Source/choptuik-i1203/hp
echo "start lam0 $LAM0 $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched.py root $O/step2/root_both_m96.jsonl $STATE --lam0=$LAM0 --xtol=1e-11 --match=valley --both --threads=$THREADS --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
