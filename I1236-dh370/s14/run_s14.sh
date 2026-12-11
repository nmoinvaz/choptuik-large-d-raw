#!/bin/bash
# usage: run_s14.sh <tag> <cap seconds> [extra args]; S14: the saved K of S13 refined with its own dd product, M 256, 2 threads
tag=$1; cap=$2; shift 2
raw=$HOME/Source/i1236-raw-stage/I1236-dh370/s14
mkdir -p $raw
st=$HOME/Source/i1236-raw-stage/I1236-dh370/s9/m256k/lowDhm_x0.000157-0.975_D3.0500_M256_kplan.npz
export HP_DENSE_M_MAX=192 OMP_NUM_THREADS=1
cd ~/Source/choptuik-1236/hp
taskset -c 10,11 /usr/bin/time -v timeout $cap nice -n 10 ~/Source/venv-s13/bin/python -I s9_check.py \
  --state=$st --out=$HOME/Source/i1236-dh370-work/s13 --threads=2 --tests=KD --eta=1e-4 \
  --kfile=$HOME/Source/i1236-dh370-work/s13/K_M256_kplan.npz --jetvecs=2 \
  --kref=$HOME/Source/i1236-raw-stage/I1236-dh370/s13/m256k/s9_M256_k13.json \
  --res=$raw --tag=_$tag "$@" > $raw/s14_M256_$tag.log 2> $raw/s14_M256_$tag.time
echo "exit $?" >> $raw/s14_M256_$tag.time
