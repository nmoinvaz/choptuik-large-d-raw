#!/bin/bash
cd /home/nathan/Source/choptuik-1326s78/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
O=/home/nathan/Source/out-1326s78/b140
exec timeout 3600 nice -n 12 /home/nathan/Source/venv-1326n/bin/python ladder_solve.py solve $O/rg2/g7_x0.15_xh0.8.npz $O/s48_k11.npz --D=140 --M=48 --first=3 --kf=11 --ks=500 --threads=4 --tol=1e-6 > $O/s48_k11.log 2>&1
