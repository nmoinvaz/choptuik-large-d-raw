#!/bin/bash
cd /home/nathan/Source/out-1236
export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
date -u +%H:%M > diag_real.start
taskset -c 0-3 nice -n 19 /home/nathan/Source/venv-1236/bin/python -u diag_real.py > diag_real.log 2>&1
echo "exit $?" >> diag_real.log
