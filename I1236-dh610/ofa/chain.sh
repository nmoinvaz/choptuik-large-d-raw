#!/bin/bash
# one chain, run detached: M 32 sweeps, the real derivative, then M 40
export RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
PY=/home/nathan/Source/venv-1236/bin/python
S=/home/nathan/Source/choptuik-1236/hp/complexd_delta.py
O=/home/nathan/Source/out-1236/ofa
cd $O
run() { taskset -c 0-1 nice -n 19 $PY -u $S "$@"; }
run solve --Dre=4 --M=32 --state=$O/real_D4_M32.npz --ys=0.015625,0.03125,0.0625,0.125,0.25,0.5,1 --conj_at=0.0625 --out=$O > d4m32.log 2>&1; echo "exit $?" >> d4m32.log
run solve --Dre=5 --M=32 --state=$O/real_D5_M32.npz --ys=0.0625,0.125,0.25,0.5,1 --out=$O > d5m32.log 2>&1; echo "exit $?" >> d5m32.log
run real --Dre=4 --M=32 --state=$O/real_D4_M32.npz --out=$O > real4m32.log 2>&1; echo "exit $?" >> real4m32.log
run solve --Dre=5 --M=40 --state=$O/real_D5_M40.npz --ys=0.0625,0.125,0.25,0.5,1 --out=$O > d5m40.log 2>&1; echo "exit $?" >> d5m40.log
run solve --Dre=4 --M=40 --state=$O/real_D4_M40.npz --ys=0.0625,0.125,0.25,0.5,1 --out=$O > d4m40.log 2>&1; echo "exit $?" >> d4m40.log
echo "chain done" > chain.done
