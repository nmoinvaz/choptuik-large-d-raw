#!/bin/bash
# step 3: D_m's root at M' 128 in lam(M' 96) +- 1e-3 (step 2's root 6.125169893224386). Arguments: OUT_DIR STATE A B.
O=$1; STATE=$2; A=$3; B=$4
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched_bracket.py root $O/step3/root_m128.jsonl $STATE $A $B --xtol=1e-11 --match=valley --threads=6 --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
