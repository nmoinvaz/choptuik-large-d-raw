#!/bin/bash
# the certified M = 5 box with the guards: box run, Krawczyk, controls, d2check, recheck (from solver/proof/)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370/final
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -u '+%F %T start M5'
nice -n 10 $PY -u certify_M2.py box 5 --chart=data/A_M2_chart_M5.json --h=1e-10 --w=1e-18,1e-19 --out=$RAW/A_M2_box_M5_1e-10.json --log=$RAW/A_M2_box_M5_1e-10.log; echo "box exit $?"
nice -n 10 $PY certify_M2.py krawczyk --box=$RAW/A_M2_box_M5_1e-10.json --shrink --hier > $RAW/krawczyk_M5_1e-10.log 2>&1; echo "krawczyk exit $?"
nice -n 10 $PY certify_M2.py controls --box=$RAW/A_M2_box_M5_1e-10.json > $RAW/controls_M5_1e-10.log 2>&1; echo "controls exit $?"
nice -n 10 $PY certify_M2.py d2check --box=$RAW/A_M2_box_M5_1e-10.json --fd=data/A_M2_fd_M5.json > $RAW/d2check_M5_1e-10.log 2>&1; echo "d2check exit $?"
nice -n 10 $PY certify_M_recheck.py $RAW/A_M2_box_M5_1e-10.json > $RAW/recheck_M5_1e-10.log 2>&1; echo "recheck exit $?"
nice -n 10 $PY certify_M_recheck.py $RAW/A_M2_box_M5_1e-10.json --mutate > $RAW/recheck_M5_1e-10_mutate.log 2>&1; echo "recheck mutate exit $?"
date -u '+%F %T end M5'
