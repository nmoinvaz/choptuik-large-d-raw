#!/bin/bash
# order fixed by t5: control, second 12, roots, known 12, then the fine scans
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-forms-rate/Scripts/python.exe
H=$HOME/Source/choptuik-1326f/hp/second_rates.py
S=$HOME/Source/out-1326f/states
O=$HOME/Source/out-1326f/run
L12=0.1,1.2,2.3,3.4,4.5,5.6,6.7,7.8,8.9,10.0,11.1,12.0
$PY $H check $S/known_D1291.npz --expect=2.0023321117366066 > $O/control.log 2>&1; echo "exit $?" >> $O/control.log
$PY $H scan $O/second.jsonl $S/second_D1291.npz --lams=$L12 > $O/second_scan12.log 2>&1
$PY $H roots $O/second_rates_raw.csv $S/second_D1291.npz --scan=$O/second.jsonl > $O/second_roots12.log 2>&1
$PY $H scan $O/known.jsonl $S/known_D1291.npz --lams=$L12 > $O/known_scan12.log 2>&1
$PY $H roots $O/known_rates_raw.csv $S/known_D1291.npz --scan=$O/known.jsonl > $O/known_roots12.log 2>&1
echo done12 > $O/done12
