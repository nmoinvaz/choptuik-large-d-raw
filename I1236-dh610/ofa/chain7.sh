#!/bin/bash
export RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
PY=/home/nathan/Source/venv-1236/bin/python
S=/home/nathan/Source/choptuik-1236/hp/complexd_delta.py
O=/home/nathan/Source/out-1236/ofa
cd $O
for M in 32 40; do
  taskset -c 0-1 nice -n 19 $PY -u $S real --Dre=5 --M=$M --state=$O/real_D5_M$M.npz --out=$O > real5m$M.log 2>&1; echo "exit $?" >> real5m$M.log
done
echo done > chain7.done
