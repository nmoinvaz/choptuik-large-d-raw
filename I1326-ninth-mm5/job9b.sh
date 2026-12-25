source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
W=$O/d74; cd $C; date -u
nice -n 10 $P -u ninth_start.py $W/x9b.npz 9 $(for k in 4 5 6 7 8; do echo $k=$W/b$k.npz; done) --start=$W/w9a.npz --W= --free=0 --k=3; echo rc=$?; date -u; echo DONE
