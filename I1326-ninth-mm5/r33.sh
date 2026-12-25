# bash r33.sh SOLUTION D...: the M 33 row from the M 25 state of r<SOLUTION>
source ~/Source/out-1326n9/nenv.sh; s=$1; shift
for d in "$@"; do $PY ladder_series.py climb $N/s/r$s $s $d $N/s/r$s/s${s}_D${d}_M25_J130.npz 130 25 33; done; echo DONE
