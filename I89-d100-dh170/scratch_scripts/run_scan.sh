#!/bin/bash
P=/home/nathan/Source/venv-1326s5/bin/python; S=/home/nathan/Source/choptuik-89hb/solver/inner_conv/far_weighted_whole.py; C=/home/nathan/Source/out-89hb/c/c90_73_90_100.npz
O=/home/nathan/Source/choptuik-89hb/solver/inner_conv/data/far_weighted_whole_scan.csv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 12 $P $S scan run_M33_M2_127.json --state=$C --r=0.04 --J0=90,45 --d2=0.16192,0.16301 --M2=85:140:6 --defect90=2.0838e-15 --defect45=4.2226e-15 --csv=$O || exit 1
for r in 0.035 0.045 0.05; do
  nice -n 12 $P $S scan run_rho_$r.json --state=$C --r=$r --J0=90,45 --d2=0.16192,0.16301 --M2=85:260:6 --csv=$O --append=1 || exit 1
done
