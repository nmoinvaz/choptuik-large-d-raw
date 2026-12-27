#!/bin/bash
# usage: solve2.sh START OUT CUTS [extra args]: the staged solve with its own cut list
cd /home/nathan/Source/out-1331rates
S=$1; O=$2; C=$3; shift 3
export RAYON_NUM_THREADS=4
nice -n 12 target/quick/rtshoot newton $S $O --prec=q --weak=80 --iter=8 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --chord=1e-20 --cut=$C "$@"
echo "exit $?"
