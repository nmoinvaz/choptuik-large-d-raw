#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes/second
cd /Users/nathan/Source/choptuik-1330modes/solver/newmath || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore "$@"; c=$?; echo "exit $c"; return $c; }
run paper_review_phys_limits.py --again=7 --matrix=49 --runs=131:33,131:41 --save="$O/again7" --csv="$O/limits_7.csv"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done second7a"
