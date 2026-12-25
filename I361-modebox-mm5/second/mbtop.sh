#!/bin/bash
# after f1.npz: the check and its mutations, then the line Re -0.1 from 2.72 up with the larger box
cd /Users/nathan/Source/out-361/mb2; P=/Users/nathan/Source/venv-1128m/bin/python; export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
grep -q "^rc 0" f1.log || { echo "STOP: no fields" >> top.log; exit 1; }
nice -n 10 $P -u mode_box.py run f1.npz 60 31 --re=-0.1 --from=2.74 --to=3.83 --r=0.06 --rmax=0.13 --M2=$1 --dm=26 --procs=$2 --out=b1_m01_top.jsonl >> top.log 2>&1; echo "rc $?" >> top.log
