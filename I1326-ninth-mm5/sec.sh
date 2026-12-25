source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2
W=$O/second9; mkdir -p $W; cd $C; date -u
PYTHONPATH=$C nice -n 10 $P $O/scripts/prep.py 17 150 $W/c 6=$R/bl74_6.npz 7=$R/bl74_7.npz 8=$R/table/i8_D74_17_150.npz
nice -n 10 $P -u ninth_start.py $W/second_17_150.npz 9 6=$W/c6.npz 7=$W/c7.npz 8=$W/c8.npz --law='1/(n+2)' --W=10:4,0.1:4,0.01:4 --free=12; echo rc=$?; date -u
echo DONE
