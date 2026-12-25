#!/bin/bash
# map2.sh: our states on RT coordinates in 140 bits, last node 1 - 4/D
cd ~/Source/out-1328d; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9
run(){ echo "== $1 M $2 $4 $(date -u +%T)"; nice -n 10 uv run --no-project --python 3.14 --with gmpy2 --with numpy --with scipy python ref/solver/rt/rt_shoot_map.py hp/$1.npz st/$3_M$2.rts --M=$2 --nodes=$4 --bits=140 > log/map2_$1_M$2.log 2>&1; echo "$1 rc $? $(date -u +%T)"; }
run a200 32 d200 $N,0.98 & run a100 32 d100 $N,0.96; wait
