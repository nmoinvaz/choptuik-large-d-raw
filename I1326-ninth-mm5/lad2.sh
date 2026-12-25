source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$O/ladder9; cd $C; date -u
S() { echo "=== $1 from $2 ${@:3}"; nice -n 10 $P -u conv_fast.py weak2 solve $L/$2.npz --out=$L/$1.npz "${@:3}"; echo "rc=$?"; date -u; }
J() { echo "=== jstep $1"; nice -n 10 $P -u conv_fast.py weak2 jstep $L/$1.npz; date -u; }
S i9_D74_21_150 i9_D74_17_150 --lift=21:150; J i9_D74_21_150
S i9_D74_17_150_a033 i9_D74_17_150 --a=0.033; J i9_D74_17_150_a033
S i9_D74_25_150 i9_D74_21_150 --lift=25:150; J i9_D74_25_150
S i9_D74_17_170_a025 i9_D74_17_150 --lift=17:170 --a=0.025; J i9_D74_17_170_a025
S i9_D74_17_170 i9_D74_17_150 --lift=17:170; J i9_D74_17_170
echo DONE
