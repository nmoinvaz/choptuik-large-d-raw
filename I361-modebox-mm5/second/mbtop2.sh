#!/bin/bash
# the upper half of the line Re -0.1, beside the run that comes up from 2.74 (mode_path.py joins both files)
export PATH=$HOME/.local/bin:$PATH; wait-arriba log --pattern "controls end" --interval 20s --timeout 3h /Users/nathan/Source/out-361/mb2/ctl.rc > /dev/null 2>&1
cd /Users/nathan/Source/out-361/mb2; P=/Users/nathan/Source/venv-1128m/bin/python; export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 $P -u mode_box.py run f1.npz 60 31 --re=-0.1 --from=3.35 --to=3.83 --r=0.06 --rmax=0.13 --M2=91 --dm=26 --procs=5 --out=b1_m01_top2.jsonl >> top2.log 2>&1; echo "rc $?" >> top2.log
