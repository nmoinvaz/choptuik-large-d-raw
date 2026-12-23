#!/bin/bash
# usage: roots.sh NAME STATE SCAN.jsonl ; dd bracket_root over the sign changes in SCAN, 2 threads
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-forms-rate/Scripts/python.exe
H=$HOME/Source/choptuik-1326f/hp/second_rates.py
S=$HOME/Source/out-1326f/states
O=$HOME/Source/out-1326f/run/roots
$PY $H roots $O/$1.csv $S/${2}_D1291.npz --scan=$3 --threads=2 > $O/$1.log 2>&1
echo "exit $?" >> $O/$1.log
