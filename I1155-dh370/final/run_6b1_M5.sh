#!/bin/bash
# lemma 6b1(5) on the M = 5 certificate's box (h = 1e-18, centre = p^ of data/A_M2_box_M5_1e-10.json) with the guards of #1155:
# the C1 ray, the innermost row 17 first (pilot, stop if a disc is not certified), the other 17 rows four at a time, check,
# check --drop=9,5 (must fail), mutate --j=0 (must certify no disc), c1check and its nov control.
# Run from the pinned worktree /home/nathan/Source/choptuik-oldtasks-1155c (79fe3026: the final fixed_point_M.py, sha256 prefix
# 2db81976f88a795c, and the guard fixes of the review), solver/proof/, under systemd-run --user. The rows wait until the
# certificate reruns (units i1155-final-*) have ended, so that no more than four processes run.
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370/final
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /home/nathan/Source/choptuik-oldtasks-1155c/solver/proof || exit 9
P=$($PY -c "import json; print(','.join(json.load(open('data/A_M2_box_M5_1e-10.json'))['p']))")
RUNS=$RAW/lemma6b1_runs_M5_cert
C="--M=5 --h=1e-18 --runsdir=$RUNS --x=$P"
mkdir -p $RUNS
echo "$(date -u '+%F %T') start ray"
nice -n 10 $PY -u lemma6b1_cover_M.py ray --c1 $C > $RAW/cover_M5_cert_ray.log 2>&1; rc=$?; echo "ray exit $rc"; [ $rc = 0 ] || exit $rc
echo "$(date -u '+%F %T') row 17 (pilot)"
nice -n 10 $PY -u lemma6b1_cover_M.py row $C --j=17 > $RAW/cover_M5_cert_row17.log 2>&1; rc=$?; echo "row 17 exit $rc"; [ $rc = 0 ] || exit $rc
grep -q "ok False" $RAW/cover_M5_cert_row17.log && { echo "row 17 has an uncertified disc: stop"; exit 3; }
while systemctl --user list-units 'i1155-final-*' --no-legend | grep -q running; do sleep 120; done
echo "$(date -u '+%F %T') rows 0-16, four at a time"
export PY C RAW
seq 0 16 | xargs -P 4 -I{} bash -c 'nice -n 10 $PY -u lemma6b1_cover_M.py row $C --j={} > $RAW/cover_M5_cert_row{}.log 2>&1; echo "row {} exit $?"'
echo "$(date -u '+%F %T') rows done"
nice -n 10 $PY lemma6b1_cover_M.py check $C --json=$RAW/lemma6b1_check_M5_cert.json > $RAW/lemma6b1_check_M5_cert.log 2>&1; echo "check exit $?"
nice -n 10 $PY lemma6b1_cover_M.py check $C --drop=9,5 > $RAW/lemma6b1_check_M5_cert_drop95.log 2>&1; echo "check --drop=9,5 exit $? (3 expected)"
nice -n 10 $PY lemma6b1_cover_M.py check $C --mutate=g0 > $RAW/lemma6b1_check_M5_cert_mutate_g0.log 2>&1; echo "check --mutate=g0 exit $? (3 expected)"
nice -n 10 $PY lemma6b1_cover_M.py c1check $C > $RAW/lemma6b1_c1check_M5.log 2>&1; echo "c1check exit $?"
nice -n 10 $PY lemma6b1_cover_M.py c1check --mutate=nov $C > $RAW/lemma6b1_c1check_M5_nov.log 2>&1; echo "c1check --mutate=nov exit $? (3 expected at h = 1e-18: the planted points equal x^ in doubles, I37-macm3)"
nice -n 10 $PY lemma6b1_cover_M.py mutate $C --j=0 > $RAW/lemma6b1_mutate_row0_M5.log 2>&1; echo "mutate --j=0 exit $? (0 expected)"
echo "$(date -u '+%F %T') end 6b1(5)"
