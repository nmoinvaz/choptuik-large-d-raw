#!/bin/bash
# usage: final.sh NAME "logprofile flags" "run flags"
cd ~/wballclose/solver/inner_conv; C=$HOME/in361b/centre_36_m131.json; N=$1; O=$HOME/outballclose/final; mkdir -p $O; export OMP_NUM_THREADS=1
nice -n 10 ~/venv/bin/python mode_cut.py logprofile $C --af=0.2 --q=0.8 --abs=1.37e-20 --tailmult=2e4 --kappa=1e-4 --JM=128 --nth=1200 --sigmas=0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6 $2 --out=$O/$N.npz > $O/${N}_lp.log 2>&1
nice -n 10 ~/venv/bin/python mode_cut.py run $C $O/$N.npz --Nmax=101 --K=400 --label=$N $3 --out=$O/${N}.csv > $O/${N}_run.log 2>&1
