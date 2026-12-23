#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-forms-rate/Scripts/python.exe
H=$HOME/Source/choptuik-1326f/hp/second_rates.py
S=$HOME/Source/out-1326f/states
O=$HOME/Source/out-1326f/run
$PY $H scan $O/qdchk.jsonl $S/second_D1291.npz --lams=11.100000000001 --parts=4 --threads=2 > $O/qdchk.log 2>&1
echo "exit $?" >> $O/qdchk.log
