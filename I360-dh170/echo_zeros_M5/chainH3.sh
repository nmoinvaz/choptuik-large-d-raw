#!/bin/bash
PY=/home/nathan/Source/venv-m937/bin/python
O=/home/nathan/Source/out-360s5
B=$O/boxes/box_M5_s2b_1e-16.json
X=$(cat $O/p_s2b.txt)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CERTIFY_M_NTAY=28 CERTIFY_M_NJAC=16
wait-arriba unit i360s5-chk16c --timeout 90m
date -u
$PY certify_M2.py export6a --box=$B --out=$O/h3/export6a_s2b.json; echo "export6a rc $?"
$PY lemma6_jump_M.py --M=5 --box=$O/h3/export6a_s2b.json --x=$X --rp=0.08 --k=20 --check-centre; echo "check-centre rc $?"
date -u
$PY lemma6_jump_M.py --M=5 --box=$O/h3/export6a_s2b.json --x=$X --rp=0.08 --k=20 --save-B=$O/h3/B_s2b.json --json=$O/h3/lemma6a_s2b.json; echo "lemma6a rc $?"
date -u
$PY lemma6_jump_M.py --M=5 --box=$O/h3/export6a_s2b.json --x=$X --rp=0.08 --k=20 --load-B=$O/h3/B_s2b.json --mutate=partial; echo "partial rc $?"
$PY lemma6_jump_M.py --M=5 --box=$O/h3/export6a_s2b.json --x=$X --rp=0.08 --k=20 --mutate=swap; echo "swap rc $?"
date -u
env COVH=1e-16 COVD=s3 $O/cov5d.sh 115:24:70,65:12:60,45:8:50,36:6:50,27:4:50,0:2:50 rows --only=7,8,9,10,11,12
