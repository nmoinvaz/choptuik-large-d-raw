#!/bin/sh
# every record of proof/A_all_box_second.md section 12, one run at a time
cd /Users/nathan/Source/choptuik-361box2/solver/inner_conv || exit 1
O=/Users/nathan/Source/out-361box2
export VECLIB_MAXIMUM_THREADS=6 OPENBLAS_NUM_THREADS=6
run() {
    log=$O/box/$1.log; shift
    nice -n 10 /usr/bin/time -l /Users/nathan/Source/venv-360n/bin/python -u nk_box_second.py "$@" --centre=$O/centre.json.gz --out=$O/box > $log 2>&1
    echo "exit $?" >> $log
    echo "$(date -u '+%H:%M:%S') $log $(tail -1 $log)"
}
run interval_0 interval 0 --probe=12
run interval_1 interval 1
run interval_2 interval 2
run interval_3 interval 3
run cover cover
run cover_gap cover --mutate=gap
run probe_noinverse interval 0 --probe=12 --probe_mutate=noinverse
run control_e0centre interval 3 --mutate=e0centre
run control_drope interval 3 --mutate=drope
run control_ainv interval 3 --mutate=ainv
echo done
