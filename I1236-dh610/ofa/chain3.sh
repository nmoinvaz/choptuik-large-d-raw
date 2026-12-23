#!/bin/bash
export RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
PY=/home/nathan/Source/venv-1236/bin/python
S=/home/nathan/Source/choptuik-1236/hp/complexd_delta.py
O=/home/nathan/Source/out-1236/ofa
cd $O
taskset -c 0-1 nice -n 19 $PY -u $S solve --Dre=4 --M=32 --state=$O/real_D4_M32.npz --resume_y=0.125 --ys=0.15625 --out=$O/dbg > dbg.log 2>&1; echo "exit $?" >> dbg.log
