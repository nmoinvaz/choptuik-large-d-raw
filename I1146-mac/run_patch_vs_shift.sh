#!/bin/bash
# usage: run_patch_vs_shift.sh HP TAILDIR K23_CSV [--mutate]; run from I1146-mac, PYTHON names an interpreter with mpmath and numpy
HP=$1; TAIL=$2; export K23_CSV=$3; shift 3
OUT=patch_vs_shift.csv; [ "$1" = "--mutate" ] && OUT=patch_vs_shift_mutate.csv
exec ${PYTHON:-python3} -I patch_vs_shift.py $HP far_shifts.csv live_0303/far_shifts_D50000_0303.csv $TAIL $OUT "$@"
