#!/bin/bash
# usage: bash box20.sh M RE0,RE1,IM0,IM1 TAG
cd /home/nathan/Source/out-1331rates
export RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "== box $1 $2 $(date -u +%T)"
nice -n 12 target/quick/rtshoot modes states/s20_M$1.rts --box=$2 > logs/box_$3.log 2>&1; echo "rc $?"
tail -2 logs/box_$3.log | cut -c1-250
echo "== done $(date -u +%T)"
