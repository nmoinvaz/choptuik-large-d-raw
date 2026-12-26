#!/bin/bash
cd /home/nathan/Source/choptuik-1326s78/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
O=/home/nathan/Source/out-1326s78/a74
exec nice -n 12 /home/nathan/Source/venv-1326n/bin/python ladder_reduce.py $O/rgxh/e7_k11_xh0.8.npz $O/m48_ks500.npz --D=74 --kf=11 --tail=11 --quot=$O/r7.json --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --steps=400 --ks=500 --M=48 --threads=2 > $O/m48_ks500.log 2>&1
