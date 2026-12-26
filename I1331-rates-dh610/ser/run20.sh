#!/bin/bash
cd /home/nathan/Source/out-1331rates/ser
date -u +%T > r20.log
OPENBLAS_NUM_THREADS=1 nice -n 12 /home/nathan/Source/venv-1326n/bin/python -u solve_d.py "$@" >> r20.log 2>&1
echo "exit $?" >> r20.log
date -u +%T >> r20.log
