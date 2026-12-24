#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
PY="nice -n 10 $HOME/venv/bin/python"; OUT=$HOME/a6; G=$OUT/gap6; cd ~/wa6/solver/inner_stokes; mkdir -p $G; touch $G/g_grid.jsonl; $PY gap_count.py list --gap=6 --out=$G/list.txt
for round in 1 2 3 4 5; do
  echo "== area 6 round $round: $(wc -l < $G/list.txt) points $(date -u +%H:%M:%S)"
  $PY third_zero.py points --grid=$OUT/seed0.jsonl --grid=$OUT/seed9.jsonl --grid=$G/g_grid.jsonl --list=$G/list.txt --out=$G/g_grid.jsonl --dir=$G/pts --procs=6 --cpu_limit=360 --reach=1.5 --stones=0.05 --max_move=0.05 --rho=0.12 --M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20
  echo "points exit $?"
  $PY gap_count.py cells --dir=$OUT --need=$G --csv=$G/cells.csv; echo "cells exit $?"
  $PY -c "import json
done={(round(float(r['A']),9),round(float(r['w']),9)) for r in map(json.loads,open('$G/g_grid.jsonl'))}
new=[l for l in open('$G/need6.txt') if tuple(round(float(x),9) for x in l.split(',')) not in done]
open('$G/list.txt','w').writelines(new)"
  [ -s $G/list.txt ] || break
done
echo "== done area 6 $(date -u +%H:%M:%S)"
