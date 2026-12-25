#!/bin/bash
# map1.sh: our states on RT coordinates, last node 1 - 4/D
cd ~/Source/out-1328d; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9
run(){ echo "== $1 M $2 $4 $(date -u +%T)"; nice -n 10 ~/Source/venv-1274/bin/python ref/solver/rt/rt_shoot_map.py hp/$1.npz st/$3_M$2.rts --M=$2 --nodes=$4 --bits=64 2>&1; echo "rc $?"; }
for m in 32 16 24 48; do
run a61 $m d61 $N,0.935 & run a100 $m d100 $N,0.96; wait
run a200 $m d200 $N,0.98 & run a250 $m d250 $N,0.984; wait
run d1000 $m d1000 $N,0.98,0.996
done
