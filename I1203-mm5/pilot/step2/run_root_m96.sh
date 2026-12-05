#!/bin/bash
# step 2: D_m's root at M' 96 in the sign-change bracket of scan A, seeded from the scan's own rows. Arguments: OUT_DIR STATE A B.
O=$1; STATE=$2; A=$3; B=$4
cd ~/Source/choptuik-i1203/hp
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
nice -n 10 ~/venv-i1157/bin/python -u mode_matched_bracket.py root $O/step2/root_m96.jsonl $STATE $A $B --seed=$O/step2/scanA_m96.jsonl --xtol=1e-11 --match=valley --threads=6 --hmax=0.05
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
