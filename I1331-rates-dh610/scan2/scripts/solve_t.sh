#!/bin/bash
# usage: solve.sh START OUT [extra args]
cd /home/nathan/Source/out-1331rates
S=$1; O=$2; shift 2
export RAYON_NUM_THREADS=${TH:-4}
nice -n 12 target/quick/rtshoot newton $S $O --prec=q --weak=${WEAK:-80} --iter=6 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --chord=1e-20 --cut=1e-10,1e-14,1e-18,1e-22,1e-30,1e-36 "$@"
echo "exit $?"
