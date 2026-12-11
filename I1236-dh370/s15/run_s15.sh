#!/bin/bash
# usage: run_s15.sh <tag> <cap seconds> [extra args]; S15: GMRES on the jet operator, preconditioned by the f64 factor of the saved K, M 256, 2 threads
tag=$1; cap=$2; shift 2
raw=$HOME/Source/i1236-raw-stage/I1236-dh370/s15
mkdir -p $raw
st=$HOME/Source/i1236-raw-stage/I1236-dh370/s9/m256k/lowDhm_x0.000157-0.975_D3.0500_M256_kplan.npz
export HP_DENSE_M_MAX=192 OMP_NUM_THREADS=1
cd ~/Source/choptuik-1236/hp
taskset -c 10,11 /usr/bin/time -v timeout $cap nice -n 10 ~/Source/venv-s13/bin/python -I s9_check.py \
  --state=$st --out=$HOME/Source/i1236-dh370-work/s13 --threads=2 --tests=KG --eta=1e-4 \
  --kfile=$HOME/Source/i1236-dh370-work/s13/K_M256_kplan.npz \
  \
  --res=$raw --tag=_$tag "$@" > $raw/s15_M256_$tag.log 2> $raw/s15_M256_$tag.time
echo "exit $?" >> $raw/s15_M256_$tag.time
