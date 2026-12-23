#!/bin/bash
# usage: qd.sh NAME "state:lams" ["state:lams" ...]; one process, 2 threads, quad-double
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-forms-rate/Scripts/python.exe
H=$HOME/Source/choptuik-1326f/hp/second_rates.py
S=$HOME/Source/out-1326f/states
O=$HOME/Source/out-1326f/run
N=$1; shift
for a in "$@"; do
  st=${a%%:*}; l=${a#*:}
  $PY $H scan $O/qd$N.jsonl $S/${st}_D1291.npz --lams=$l --parts=4 --threads=2 >> $O/qd$N.log 2>&1
done
echo "exit $?" >> $O/qd$N.log
