# bash jr.sh SOLUTION "DIRS" D...: the table's rows with their J step (dirs below newton/s)
source ~/Source/out-1326n9/nenv.sh; sol=$1; dirs=$(for d in $2; do printf '%s,' $N/s/$d; done); shift 2
for d in "$@"; do $PY ladder_series.py jrow $N/s/j$sol $sol $d --from=${dirs%,} $DJ; done; echo DONE
