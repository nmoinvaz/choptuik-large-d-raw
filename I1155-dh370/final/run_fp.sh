#!/bin/bash
# fixed_point_M.py's own checks and the start-data coverage checks with the guards (from solver/proof/)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370/final
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -u '+%F %T start fp'
run() { local name=$1; shift; nice -n 10 "$@" > $RAW/$name.log 2>&1; echo "$name exit $?"; }
run fp_check_m1 $PY fixed_point_M.py --check-m1
run fp_M3 $PY fixed_point_M.py --M=3
run fp_M3_diag_cbox $PY fixed_point_M.py --M=3 --diag --r0=0.0741 --arg=5pi/16 --cbox=1e-3
run fp_M5_diag_cbox $PY fixed_point_M.py --M=5 --diag --r0=0.0622 --arg=5pi/16 --cbox=1e-3
run fp_check_series_M3 $PY fixed_point_M.py --M=3 --check-series
run fp_table_M3 $PY fixed_point_M.py --table --Ms=3 --json=$RAW/fixed_point_M_table_M3.json
run fp_table_M5 $PY fixed_point_M.py --table --Ms=5 --json=$RAW/fixed_point_M_table_M5.json
run fp_data_table_M3 $PY fixed_point_M.py --data-table --Ms=3 --json=$RAW/fixed_point_M_data_M3.json
run fp_data_table_M5 $PY fixed_point_M.py --data-table --Ms=5 --json=$RAW/fixed_point_M_data_M5.json
run start_cover_M2_M5 $PY start_cover_M2.py --rerun
run start_cover_M2_M3 $PY start_cover_M2.py --box=data/A_M_box_M3_1e-10.json --rerun
run start_cover_lemmas_M3 $PY start_cover_lemmas_M.py --M=3 --rerun
run lemma6_usys_M $PY lemma6_usys_M.py
date -u '+%F %T end fp'
