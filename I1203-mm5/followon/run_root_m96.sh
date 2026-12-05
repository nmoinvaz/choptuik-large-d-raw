#!/bin/bash
# D_m's root at M' 96 in the sign-change bracket, seeded from scan A and scan B rows. Arguments: PARAMS OUT_DIR A B. Env THREADS.
. $1; O=$2; A=$3; B=$4; THREADS=${THREADS:-6}
STATE=$(bash $(dirname $0)/state_of.sh $O 96)
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC bracket [$A, $B]"
SEED=$O/step2/scanA_m96.jsonl
[ -f $O/step2/scanB_m96.jsonl ] && cat $O/step2/scanB_m96.jsonl >> $O/step2/seed_m96.jsonl.tmp
cat $SEED >> $O/step2/seed_m96.jsonl.tmp; mv $O/step2/seed_m96.jsonl.tmp $O/step2/seed_m96.jsonl
nice -n 10 ~/venv-i1157/bin/python -u mode_matched_bracket.py root $O/step2/root_m96.jsonl $STATE $A $B --seed=$O/step2/seed_m96.jsonl --xtol=1e-11 --match=valley --threads=$THREADS --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
