#!/bin/bash
# usage: scan.sh NAME h2env
cd ~/wballclose/solver/inner_conv; C=$HOME/in361b/centre_36_m131.json; N=$1; E=$2; O=$HOME/outballclose/float
export OMP_NUM_THREADS=1
nice -n 10 ~/venv/bin/python mode_cut.py logprofile $C --Js=80 --af=0.2 --q=0.8 --abs=1.37e-20 --tailmult=2e4 --kappa=1e-4 --JM=128 --nth=1200 --sigmas=0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6 --Ns=101 --h2=plain --h3=extend --h2env=$E --out=$O/$N.npz > $O/${N}_lp.log 2>&1
nice -n 10 ~/venv/bin/python mode_cut.py run $C $O/$N.npz --Ns=101 --Nmax=101 --K=400 --label=$N --out=$O/${N}_run.csv > $O/${N}_run.log 2>&1
