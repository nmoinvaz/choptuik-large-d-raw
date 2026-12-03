#!/bin/bash
# the first-order M = 3 certificate (A_M.md section 6.2) with the guards, then its start-data coverage (from solver/proof/)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370/final
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
B=$RAW/A_M_box_M3_1e-10.json
date -u '+%F %T start M3 first order'
nice -n 10 $PY -u certify_M.py box 3 --centre=data/A_M_refine_M3_c.json --use_out --h=1e-10 --w=4e-16 --out=$B --log=$RAW/A_M_box_M3_1e-10.log > $RAW/A_M_box_M3_1e-10.out 2>&1; echo "box exit $?"
nice -n 10 $PY certify_M.py krawczyk --box=$B --hier > $RAW/A_M_krawczyk_M3_1e-10.log 2>&1; echo "krawczyk exit $?"
nice -n 10 $PY certify_M.py krawczyk --box=$B --hier --mutate=hier > $RAW/A_M_krawczyk_M3_1e-10_mutate_hier.log 2>&1; echo "krawczyk hier mutation exit $? (1 expected)"
nice -n 10 $PY certify_M.py controls --box=$B > $RAW/A_M_controls_M3_1e-10.log 2>&1; echo "controls exit $?"
nice -n 10 $PY certify_M_recheck.py $B > $RAW/A_M_recheck_M3_1e-10.log 2>&1; echo "recheck exit $?"
nice -n 10 $PY certify_M_recheck.py $B --mutate > $RAW/A_M_recheck_M3_1e-10_mutate.log 2>&1; echo "recheck mutation exit $? (1 expected)"
nice -n 10 $PY certify_M.py export6a --box=$B --out=$RAW/A_M_6a_M3_1e-10.json > $RAW/A_M_export6a_M3.log 2>&1; echo "export6a exit $?"
nice -n 10 $PY start_cover_M2.py --box=$B > $RAW/start_cover_M3_new.log 2>&1; echo "start_cover (stored rows) exit $? (1 expected)"
nice -n 10 $PY start_cover_M2.py --box=$B --rerun > $RAW/start_cover_M3_new_rerun.log 2>&1; echo "start_cover --rerun exit $?"
nice -n 10 $PY start_cover_M2.py --box=$B --rerun --mutate=overlap > $RAW/start_cover_M3_new_rerun_overlap.log 2>&1; echo "start_cover overlap mutation exit $? (1 expected)"
date -u '+%F %T end M3 first order'
