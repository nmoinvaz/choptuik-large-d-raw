#!/bin/bash
# usage: run_s13.sh <tag> <cap seconds> [extra args]; S13: K and C1 on one saved set of columns, M 256 on the kernel's plan
tag=$1; cap=$2; shift 2
raw=$HOME/Source/i1236-raw-stage/I1236-dh370/s13/m256k
mkdir -p $raw $HOME/Source/i1236-dh370-work/s13
st=$HOME/Source/i1236-raw-stage/I1236-dh370/s9/m256k/lowDhm_x0.000157-0.975_D3.0500_M256_kplan.npz
export HP_DENSE_M_MAX=192
cd ~/Source/choptuik-1236/hp
taskset -c 0-7 /usr/bin/time -v timeout $cap nice -n 10 ~/Source/venv-s13/bin/python -I s9_check.py \
  --state=$st --out=$HOME/Source/i1236-dh370-work/s13 --threads=8 --tests=KS --eta=1e-4 \
  --kfile=$HOME/Source/i1236-dh370-work/s13/K_M256_kplan.npz --kvars=f64,eq8 \
  --kref=$HOME/Source/i1236-raw-stage/I1236-dh370/s9/m256k/s9_M256_k_kplan7.json \
  --res=$raw --tag=_$tag "$@" > $raw/s13_M256_$tag.log 2> $raw/s13_M256_$tag.time
echo "exit $?" >> $raw/s13_M256_$tag.time
