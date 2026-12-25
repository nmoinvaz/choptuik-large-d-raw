source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd $C; date -u; H=$O/ladder9/i9_D74_17_150.npz; for D in 76 79 83 89 97; do H=$H,$O/walk9/D$D.npz; done
nice -n 10 $P -u ninth_walk.py $H $O/walk9 110,130; echo rc=$?; date -u
nice -n 10 $P -u ninth_walk.py $H,$O/walk9/D110.npz,$O/walk9/D130.npz $O/walkmut 150 --mutate=dropR; echo rc_dropR=$?; echo DONE
