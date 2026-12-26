#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes/second
cd /Users/nathan/Source/choptuik-1330modes/solver/newmath || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore "$@"; c=$?; echo "exit $c"; return $c; }
grid=0,1,2
run paper_review_phys_modes.py "$O" --sol=7 --J=130 --M=25 --near="$grid" --csv="$O/winding_7_J130_M25.csv"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done second7w"
