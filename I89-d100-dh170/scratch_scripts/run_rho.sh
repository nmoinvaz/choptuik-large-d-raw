#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=/home/nathan/Source/venv-1326s5/bin/python; S=/home/nathan/Source/choptuik-89hb/solver/inner_conv/far_weighted_whole.py; C=/home/nathan/Source/out-89hb/c/c90_73_90_100.npz
cd /home/nathan/Source/out-89hb/scratch
for r in 0.035 0.045 0.05; do
nice -n 12 $P -u $S run $C --M=33 --M2=35 --Lm=75 --r=$r --J0=90,45 --d2=0.16192,0.16301 --label=rho_$r --out=run_rho_$r.json > run_rho_$r.log 2>&1
for i in 0 1; do nice -n 12 $P $S highterms run_rho_$r.json --i=$i --state=$C --M2=109 --r=$r > hi_rho_${r}_$i.json 2>&1; done
done
