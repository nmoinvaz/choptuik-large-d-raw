source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$O/ladder9; cd $C; date -u
S() { echo "=== $1 from $2 ${@:3}"; nice -n 10 $P -u conv_fast.py weak2 solve $L/$2.npz --out=$L/$1.npz "${@:3}"; echo "rc=$?"; date -u; }
J() { echo "=== jstep $1"; nice -n 10 $P -u conv_fast.py weak2 jstep $L/$1.npz; date -u; }
nice -n 10 $P -u ninth_lift.py $L/i9_D74_17_150.npz 21:150 $L/i9_D74_21_150_tail.npz
S i9_D74_21_150 i9_D74_21_150_tail; J i9_D74_21_150
echo DONE
