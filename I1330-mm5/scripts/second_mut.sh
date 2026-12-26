#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes/second
cd /Users/nathan/Source/choptuik-1330modes/solver/newmath || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $*"; nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore "$@"; echo "exit $?"; }
run paper_review_phys_modes.py --planted
run paper_review_phys_modes.py --planted --mutate=oldrule
run paper_review_phys_modes.py "$O" --sol=1 --J=60 --M=15
run paper_review_phys_modes.py "$O" --sol=1 --J=60 --M=15 --mutate=half
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done mut"
