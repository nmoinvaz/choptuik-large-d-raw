#!/bin/bash
# usage: run_s16.sh <tag> <cap seconds>; S16 step 2a: the M 256 dd blocks of the doubled Jacobian, one process, 8 threads on cores 0-7, nice 10.
# Saved block by block in $dd (local, outside the raw repo); a rerun resumes from the saved blocks.
tag=$1; cap=$2; shift 2
raw=$HOME/Source/i1236-raw-stage/I1236-dh370/s16/m256
dd=$HOME/Source/i1236-dh370-work/s16dd256
mkdir -p $raw $dd
st=$HOME/Source/i1236-raw-stage/I1236-dh370/s9/m256k/lowDhm_x0.000157-0.975_D3.0500_M256_kplan.npz
export HP_DENSE_M_MAX=192 OMP_NUM_THREADS=8
cd ~/Source/choptuik-1236/hp
taskset -c ${CPUS:-0-7} /usr/bin/time -v timeout $cap nice -n 10 ~/Source/venv-s13/bin/python -I s9_check.py \
  --state=$st --out=$HOME/Source/i1236-dh370-work/s13 --threads=8 --tests=DB --eta=1e-4 --ddir=$dd \
  --res=$raw --tag=_$tag "$@" >> $raw/s16_M256_$tag.log 2>> $raw/s16_M256_$tag.time
echo "exit $?" >> $raw/s16_M256_$tag.time
