#!/bin/bash
cd /home/nathan/Source/choptuik-1326s78/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
O=/home/nathan/Source/out-1326s78/b140
exec timeout 3600 nice -n 12 /home/nathan/Source/venv-1326n/bin/python ladder_reduce.py $O/s48_k11.npz $O/r48.npz --D=140 --M=48 --kf=11 --tail=11 --quot=/home/nathan/Source/out-1326s78/s6_win2/D140.own.json --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --steps=400 --ks=500 --threads=4 > $O/r48.log 2>&1
