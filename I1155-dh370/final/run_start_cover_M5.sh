#!/bin/bash
# start_cover_M2.py on the final-file M = 5 box: stored rows, --rerun, --selftest and the six mutations (from solver/proof/)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370/final
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
B=$RAW/A_M2_box_M5_1e-10.json
date -u '+%F %T start start_cover M5'
nice -n 10 $PY start_cover_M2.py --box=$B > $RAW/start_cover_M5.log 2>&1; echo "stored rows exit $? (0 expected)"
nice -n 10 $PY start_cover_M2.py --box=$B --rerun > $RAW/start_cover_M5_rerun.log 2>&1; echo "--rerun exit $? (0 expected)"
nice -n 10 $PY start_cover_M2.py --box=$B --selftest > $RAW/start_cover_M5_selftest.log 2>&1; echo "--selftest exit $? (0 expected)"
for m in widen edge centre cauchy ray trunc; do
    nice -n 10 $PY start_cover_M2.py --box=$B --mutate=$m > $RAW/start_cover_M5_mutate_$m.log 2>&1; echo "--mutate=$m exit $? (1 expected)"
done
date -u '+%F %T end start_cover M5'
