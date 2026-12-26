#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes/second
cd /Users/nathan/Source/choptuik-1330modes/solver/newmath || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore "$@"; echo "exit $?"; }
run paper_review_phys_modes.py "$O" --sol=6 --J=115 --M=21 --near=0,1,2,2.1+1.1j,2.67+2.17j,3.22+3.24j,3.78+4.33j,4.33+5.32j --csv="$O/modes_6_J115_M21_near.csv"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done near"
