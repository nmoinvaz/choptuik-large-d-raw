#!/bin/bash
# usage: run.sh OUTJSONL STATE... : jacsv.py (form S Jacobian at kfreeze 13, D held fixed) for each state
source ~/Source/venv-1326m/bin/activate
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
out=$1; shift
for s in "$@"; do
  nice -n 19 python3 ~/Source/out-1326m/cond/jacsv.py $s --out=$out >> ${out%.jsonl}.log 2>&1
  echo "$s rc=$?" >> ${out%.jsonl}.log
done
