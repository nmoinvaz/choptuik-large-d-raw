source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd $C; date -u; nice -n 10 $P -u ninth_walk.py $R/table/i8_D74_17_150.npz,$O/walk8/D76.npz $O/walk8 79,83,89,97,110,130,170,250,500,inf; echo rc=$?; date -u; echo DONE
