#!/bin/bash
# C3 of #1232 Stage A (criteria.md A7): the N 32 on-cut state at X resampled to N 48 and N 64 and re-solved at the same D. Usage:
# chain_A_C3.sh STATE.npz TAG. N 32 runs the descent; refine_c.py keeps the RK counts of the state's Delta_ref. One thread.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
for N in 48 64; do
  $R $C/refine_c.py $1 $N $S/march/refine_$2 > $S/logs/A_C3_$2_N$N.log 2>&1; echo "refine exit $?" >> $S/logs/A_C3_$2_N$N.log
done
