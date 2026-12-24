#!/bin/bash
# usage: h3c.sh SUB   (sub-box tag h,w3,w5; export in h3/export6a_sub_SUB.json)
PY=/home/nathan/Source/venv-m937/bin/python
O=/home/nathan/Source/out-360s5
X=$(cat $O/p_s2b.txt)
S=$1
E=$O/h3/export6a_sub_$S.json
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
date -u
$PY lemma6_jump_M.py --M=5 --box=$E --x=$X --rp=0.08 --k=20 --save-B=$O/h3/B_sub_$S.json --json=$O/h3/lemma6a_sub_$S.json; echo "lemma6a rc $?"
date -u
$PY lemma6_jump_M.py --M=5 --box=$E --x=$X --rp=0.08 --k=20 --load-B=$O/h3/B_sub_$S.json --mutate=partial; echo "partial rc $?"
$PY lemma6_jump_M.py --M=5 --box=$E --x=$X --rp=0.08 --k=20 --mutate=swap; echo "swap rc $?"
date -u
