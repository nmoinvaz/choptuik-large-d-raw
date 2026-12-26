#!/bin/bash
cd /home/nathan/Source/out-1331rates
export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
date -u +%T
nice -n 12 target/quick/rtshoot modes states/s20_M32.rts --rates=0.31,0.42,0.47 > logs/rates20_32.log 2>&1
echo "exit $?"
date -u +%T
