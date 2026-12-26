#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes/second
cd /Users/nathan/Source/choptuik-1330modes/solver/newmath || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore "$@"; c=$?; echo "exit $c"; return $c; }
run paper_review_phys_limits.py --from=7 --to=7 --matrix=49 --runs=10:33,10:41,22:41,34:41,34:49 --save="$O" --csv="$O/limits_7.csv" || exit 1
grid=$(/Users/nathan/Source/venv-1326k/bin/python -c 'import math; w = 2 * math.pi / 1.11925190; print(",".join(f"{r}+{w * k / 5:.4f}j" for r in (0, 1, 2, 3, 4, 5, 6, 8, 11, 15, 19) for k in range(6)))')
run paper_review_phys_modes.py "$O" --sol=7 --J=130 --M=25 --near="$grid" --csv="$O/modes_7_J130_M25_grid.csv"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done second7"
