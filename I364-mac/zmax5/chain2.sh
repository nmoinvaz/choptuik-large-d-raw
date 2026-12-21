#!/bin/bash
# after chain1: the kappa scan near the best kappa at M = 5 (run from this folder)
cd "$(dirname "$0")"
OUT=$(pwd)
bash run.sh zmax_M5_kappa zmax --M=5 --kappas=0.44,0.46,0.48,0.5,0.52,0.54 --ref=$OUT/zmax_M1.json --json=$OUT/zmax_M5_kappa.json
echo "chain2 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain2.log
