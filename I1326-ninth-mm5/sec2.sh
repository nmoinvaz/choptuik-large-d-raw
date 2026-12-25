source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
W=$O/second9; B=$O/d74; cd $C; date -u
nice -n 10 $P -u ninth_start.py $W/second_5678_130.npz 9 5=$B/b5.npz 6=$B/b6.npz 7=$B/b7.npz 8=$B/b8.npz --law=sqrt --W=10:4,0.1:4,0.01:4,0.001:3 --free=6 --it3=12; echo rc=$?; date -u; echo DONE
