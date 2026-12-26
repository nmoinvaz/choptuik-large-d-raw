#!/bin/bash
cd /home/nathan/Source/out-1331rates/ser
date -u +%T > r50.log
OPENBLAS_NUM_THREADS=1 nice -n 12 /home/nathan/Source/venv-1326n/bin/python -u solve_d2.py "$@" >> r50.log 2>&1
echo "exit $?" >> r50.log
date -u +%T >> r50.log
