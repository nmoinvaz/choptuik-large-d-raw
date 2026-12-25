#!/bin/bash
# layout.sh STATE KS TAG: smallest singular values with and without column scaling and one more Newton step
cd ~/Source/out-1328d; export RAYON_NUM_THREADS=4
for s in "" --scaled=1; do echo "== $3 $1 ks $2 $s $(date -u +%T)"; nice -n 10 bin/rtshoot-s svals $1 --prec=q --plan_tol=1e-42 --kt=50 --kc=90 --ks=$2 --weak=48 $s 2>&1; done
