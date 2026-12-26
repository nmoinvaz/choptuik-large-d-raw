#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd /Users/nathan/Source/choptuik-1330modes/solver/inner_conv || exit 2
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') mode_field.py spectrum n6 --J=110 --M=35 --procs=1"
/usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore mode_field.py spectrum /Users/nathan/Source/out-1330modes/law/e25/n6.txt --J=110 --M=35 --out=/Users/nathan/Source/out-1330modes/mem6 --procs=1
echo "exit $?"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done mem6"
