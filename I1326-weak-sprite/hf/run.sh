#!/bin/bash
# the count of area $1 (3: weak and fast, 4: fast): tune the base grid, then the midpoints the cells ask for, until none is new
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
PY="nice -n 10 $HOME/venv/bin/python"; OUT=$HOME/hf; G=$OUT/gap$1; mkdir -p $G/pts; cd ~/whf/solver/inner_stokes
$PY gap_count.py list --gap=$1 --out=$G/list.txt; cp -n $OUT/pil/seed0.jsonl $G/seed.jsonl; touch $G/g_grid.jsonl
for round in 0 1 2 3 4 5; do
  echo "== area $1 round $round: $(wc -l < $G/list.txt) points $(date -u +%H:%M:%S)"
  $PY third_zero.py points --grid=$G/seed.jsonl --grid=$G/g_grid.jsonl --list=$G/list.txt --out=$G/g_grid.jsonl --dir=$G/pts --procs=7 --max_move=0.05 --rho=0.12 --M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20
  echo "points exit $?"
  $PY gap_count.py cells --dir=$OUT --need=$G; echo "cells exit $?"
  $PY -c "import json
done={(round(float(r['A']),9),round(float(r['w']),9)) for r in map(json.loads,open('$G/g_grid.jsonl'))}
new=[l for l in open('$G/need$1.txt') if tuple(round(float(x),9) for x in l.split(',')) not in done]
open('$G/list.txt','w').writelines(new)"
  [ -s $G/list.txt ] || break
done
echo "== done area $1 $(date -u +%H:%M:%S)"
