source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
W=$O/d74; L=$O/ladder9; mkdir -p $L; cd $C; date -u
S() { echo "=== $1 from $2 ${@:3}"; nice -n 10 $P -u conv_fast.py weak2 solve $2 --out=$L/$1.npz "${@:3}"; echo "rc=$?"; date -u; }
J() { echo "=== jstep $1"; nice -n 10 $P -u conv_fast.py weak2 jstep $L/$1.npz; date -u; }
S i9_D74_17_130 $W/x9c.npz; J i9_D74_17_130
S i9_D74_17_150 $L/i9_D74_17_130.npz --lift=17:150; J i9_D74_17_150
S i9_D74_21_130 $L/i9_D74_17_130.npz --lift=21:130
S i9_D74_21_150 $L/i9_D74_21_130.npz --lift=21:150; J i9_D74_21_150
S i9_D74_25_150 $L/i9_D74_21_150.npz --lift=25:150; J i9_D74_25_150
S i9_D74_17_160_a025 $L/i9_D74_17_150.npz --lift=17:160 --a=0.025; J i9_D74_17_160_a025
S i9_D74_17_150_a033 $L/i9_D74_17_150.npz --a=0.033; J i9_D74_17_150_a033
echo DONE
