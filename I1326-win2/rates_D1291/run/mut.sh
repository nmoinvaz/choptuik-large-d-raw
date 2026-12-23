#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-forms-rate/Scripts/python.exe
H=$HOME/Source/choptuik-1326f/hp/second_rates.py
S=$HOME/Source/out-1326f/states
O=$HOME/Source/out-1326f/run/mut
N=$1; shift
$PY $H check $S/known_D1291.npz --expect=2.0023321117366066 --it_max=6 --threads=3 "$@" > $O/$N.log 2>&1
echo "exit $?" >> $O/$N.log
