#!/bin/bash
# seven.sh D KS [LAST]: the .9 walk's state at D without its nodes past LAST (.7), solved again in stages
cd ~/Source/out-1328d; d=$1 ks=$2 l=${3:-0.7}; t=n_${d}_L$l
~/Source/venv-1274/bin/python scratch/drop_nodes.py st/n_${d}_qd.rts st/${t}_p.rts $l
./cut.sh t $t st/${t}_p.rts st/$t.rts --prec=q --chord=1e-20 --inner=1e-20 --weak=80 --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=$ks --cut=${L:-1e-10,1e-14,1e-18,1e-22,1e-26,1e-30,1e-34,1e-20} --dirs=log/dirs_$t.csv
