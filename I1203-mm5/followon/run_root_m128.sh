#!/bin/bash
# D_m's root at M' 128 in the M' 96 root +- 1e-3. Arguments: PARAMS OUT_DIR A B. Env THREADS.
. $1; O=$2; A=$3; B=$4; THREADS=${THREADS:-6}
STATE=$(bash $(dirname $0)/state_of.sh $O 128)
mkdir -p $O/step3
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC bracket [$A, $B]"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched_bracket.py root $O/step3/root_m128.jsonl $STATE $A $B --xtol=1e-11 --match=valley --threads=$THREADS --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
