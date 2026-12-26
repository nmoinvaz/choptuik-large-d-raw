#!/bin/bash
cd /home/nathan/Source/choptuik-1326s78/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
O=/home/nathan/Source/out-1326s78/a74
exec nice -n 12 /home/nathan/Source/venv-1326n/bin/python ladder_solve.py solve $O/rg/g7_x0.15.npz $O/d7_k3.npz --D=74 --first=3 --kf=3 --ks=500 --threads=1 --tol=1e-6 > $O/d7_k3.log 2>&1
