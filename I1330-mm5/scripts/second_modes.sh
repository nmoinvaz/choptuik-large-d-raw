#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes/second
cd /Users/nathan/Source/choptuik-1330modes/solver/newmath || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore "$@"; echo "exit $?"; }
run paper_review_phys_modes.py "$O" --sol=6 --J=115 --M=21 --csv="$O/modes_6_J115_M21.csv"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done modes"
