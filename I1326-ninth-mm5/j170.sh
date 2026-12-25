source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
L=$O/ladder9; cd $C; date -u
nice -n 10 $P -u conv_fast.py weak2 solve $L/i9_D74_17_150.npz --lift=17:170 --out=$L/i9_D74_17_170.npz; echo rc=$?; date -u
nice -n 10 $P -u conv_fast.py weak2 jstep $L/i9_D74_17_170.npz; date -u
PYTHONPATH=$C nice -n 10 $P $O/scripts/prof.py $L/i9_D74_17_130.npz $L/i9_D74_17_150.npz $L/i9_D74_17_170.npz $L/i9_D74_21_150.npz; echo DONE
