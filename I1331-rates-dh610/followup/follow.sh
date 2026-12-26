#!/bin/bash
# usage: bash follow.sh STATE LOG RE:IM : the zero-finder from one complex start, 2 threads, 20 min cap
cd /home/nathan/Source/out-1331rates
export RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "== start $3 $(date -u +%T)" >> $2
timeout 1200 nice -n 12 target/quick/rtshoot modes $1 --rates=$3 >> $2 2>&1; echo "rc $? $(date -u +%T)" >> $2
