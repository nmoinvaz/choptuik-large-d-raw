#!/bin/bash
# the M = 7 measurement, its controls and the 12 x 25 grid, one after another (run from this folder)
cd "$(dirname "$0")"
OUT=$(pwd)
bash run.sh zmax_M7 b5_numeric.py zmax --M=7 --kappas=0.2,0.25,0.3,0.35,0.4,0.5,0.6 --ref=$OUT/zmax_M1.json --json=$OUT/zmax_M7.json
echo "zmax_M7 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain1.log
bash run.sh ctl_M7_jac b5_numeric.py zmax --M=7 --kappas=0.3 --mutate=jac
bash run.sh ctl_M7_drop b5_numeric.py zmax --M=7 --kappas=0.3 --mutate=drop
bash run.sh ctl_M7_trunc b5_numeric.py zmax --M=7 --kappas=0.3 --mutate=trunc
echo "controls done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain1.log
bash run.sh zmax_M7_fine b5_numeric.py zmax --M=7 --kappas=0.2,0.25,0.3,0.35,0.4,0.5,0.6 --nr=12 --na=25 --json=$OUT/zmax_M7_fine.json
echo "chain1 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain1.log
