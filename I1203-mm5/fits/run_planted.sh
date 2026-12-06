#!/bin/bash
# step 4: the planted-truth run and its two controls, concurrently (5 worker processes each, one BLAS thread per process).
# Run from I1203-mm5/fits: bash run_planted.sh. Outputs: planted*.txt, planted*.json, planted_rc.txt (the exit codes).
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=${PY:-$HOME/venv-i1157/bin/python}
for m in "" tau0 noneg; do
  suf=${m:+_mutate_$m}; arg=${m:+--mutate=$m}
  ( nice -n 10 $PY -B -I fit_gamma.py planted table_gamma.csv planted$suf.json --procs=5 $arg > planted$suf.txt 2>&1
    echo "planted ${m:--} rc $? $(date -u '+%Y-%m-%d %H:%M:%S UTC')" >> planted_rc.txt ) &
done
wait
