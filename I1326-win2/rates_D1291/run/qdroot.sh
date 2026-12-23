#!/bin/bash
# usage: qdroot.sh NAME STATE LO HI : quad-double dets at LO and HI, 2 threads
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-forms-rate/Scripts/python.exe
H=$HOME/Source/choptuik-1326f/hp/second_rates.py
S=$HOME/Source/out-1326f/states
O=$HOME/Source/out-1326f/run/roots
$PY $H scan $O/qd_$1.jsonl $S/${2}_D1291.npz --lams=$3,$4 --parts=4 --threads=2 > $O/qd_$1.log 2>&1
echo "exit $?" >> $O/qd_$1.log
