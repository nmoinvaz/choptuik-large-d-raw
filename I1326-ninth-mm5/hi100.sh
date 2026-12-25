# bash hi100.sh SOLUTION D...: rows at high D at J 100 (growth there is far above what Delta needs), M 17 and 25 from the walk from above
source ~/Source/out-1326n9/nenv.sh; s=$1; shift
for d in "$@"; do $PY ladder_series.py climb $N/s/h$s $s $d $N/s/down$s/s${s}_D${d}_M17_J130.npz 100 17 25; done; echo DONE
