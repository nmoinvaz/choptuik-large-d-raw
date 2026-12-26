#!/bin/bash
cd /home/nathan/Source/choptuik-1326s78/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
O=/home/nathan/Source/out-1326s78/a74
exec nice -n 12 /home/nathan/Source/venv-1326n/bin/python ladder_reduce.py $O/rg/g7_x0.15.npz $O/s7_m32.npz --D=74 --kf=3,5,7,9,11 --tail=5 --quot=$O/r7.json --near=1e-10 --approach=newton --dt=0.05 --dt_max=0.2 --steps=400 --ks=500 --threads=1 > $O/s7_m32.log 2>&1
