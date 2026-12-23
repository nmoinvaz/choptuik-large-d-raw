#!/bin/bash
export RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
PY=/home/nathan/Source/venv-1236/bin/python
S=/home/nathan/Source/choptuik-1236/hp/complexd_delta.py
O=/home/nathan/Source/out-1236/ofa
cd $O
wait-arriba log -p 'dDelta/dD' --timeout 3000 real4m32.log
run() { taskset -c 0-1 nice -n 19 $PY -u $S "$@"; }
run solve --Dre=5 --M=32 --state=$O/real_D5_M32.npz --resume_y=0.125 --ys=0.25,0.5,1 --out=$O > d5m32b.log 2>&1; echo "exit $?" >> d5m32b.log
run solve --Dre=5 --M=40 --state=$O/real_D5_M40.npz --ys=0.0625,0.125,0.25,0.5,1 --out=$O > d5m40.log 2>&1; echo "exit $?" >> d5m40.log
echo "chain done" > chain6.done
