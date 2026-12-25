source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd $C; date -u; H=""; for D in 89 97 110 130; do H=$H${H:+,}$O/walk8/D$D.npz; done
nice -n 10 $P -u ninth_walk.py $H $O/walk8inf_b 160,200,260,350,520,900,2000,inf; echo rc=$?; date -u; echo DONE
