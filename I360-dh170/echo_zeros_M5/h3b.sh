#!/bin/bash
PY=/home/nathan/Source/venv-m937/bin/python
O=/home/nathan/Source/out-360s5
X=$(cat $O/p_s2b.txt)
E=$O/h3/export6a_sub.json
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
date -u
$PY lemma6_jump_M.py --M=5 --box=$E --x=$X --rp=0.08 --k=20 --save-B=$O/h3/B_sub.json --json=$O/h3/lemma6a_sub.json; echo "lemma6a rc $?"
date -u
$PY lemma6_jump_M.py --M=5 --box=$E --x=$X --rp=0.08 --k=20 --load-B=$O/h3/B_sub.json --mutate=partial; echo "partial rc $?"
$PY lemma6_jump_M.py --M=5 --box=$E --x=$X --rp=0.08 --k=20 --mutate=swap; echo "swap rc $?"
date -u
