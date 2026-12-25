source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd $C; date -u; H=$R/table/i8_D74_17_150.npz; for D in 76 79 83 89 97 110 130; do H=$H,$O/walk8/D$D.npz; done
nice -n 10 $P -u ninth_walk.py $H $O/walk8 170,250,500,inf; echo rc=$?; date -u; echo DONE
