#!/bin/bash
# the last part of the line Re -0.1, beside the run that comes up from 3.35 (mode_path.py joins the files)
cd /Users/nathan/Source/out-361/mb2; P=/Users/nathan/Source/venv-1128m/bin/python; export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 $P -u mode_box.py run f1.npz 60 31 --re=-0.1 --from=3.63 --to=3.83 --r=0.024 --rmax=0.13 --M2=91 --dm=26 --procs=6 --out=b1_m01_top3.jsonl >> top3.log 2>&1; echo "rc $?" >> top3.log
