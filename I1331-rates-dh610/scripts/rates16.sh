#!/bin/bash
# usage: bash rates16.sh STATE LOG RATE... : the zero-finder from each start, 2 threads
cd /home/nathan/Source/out-1331rates
export RAYON_NUM_THREADS=${T:-2} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=$1; L=$2; shift 2
for r in "$@"; do
  echo "== start $r $(date -u +%T)"
  nice -n 12 target/quick/rtshoot modes $S --rates=$r >> $L 2>&1; echo "rc $?"
done
echo RATESDONE
