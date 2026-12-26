#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/choptuik-89hb/solver/inner_conv
for nu in 109 121; do
nice -n 12 /home/nathan/Source/venv-1326s5/bin/python -u far_weighted_quad.py phiabs /home/nathan/Source/out-89hb/c/c90_73_90_100.npz --nu1=$nu --J=90 --N=100 --Ls=140 --Lf=90 --J0=90,45 --s=2 --out=/home/nathan/Source/out-89hb/scratch/phiabs_$nu.csv
done
