#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
PY="nice -n 10 $HOME/venv/bin/python"; OUT=$HOME/a9; G=$OUT/gap9; cd ~/wa9/solver/inner_stokes; cp -r $G $OUT/gap9_pass2
T0="--grid=$HOME/hf/pil/seed0.jsonl --grid=$HOME/hf25f/gap3/g_grid.jsonl --grid=$HOME/hf25f/gap4/g_grid.jsonl --grid=$G/g_grid.jsonl"
for round in 1 2 3 4 5 6 7 8 9 10; do
  $PY $OUT/list3.py $G/g_grid.jsonl $G/list.txt || exit 1
  $PY $OUT/gc.py cells --dir=$OUT --need=$G --csv=$G/cells.csv; echo "cells exit $?"
  $PY -c "import json
done={(round(float(r['A']),9),round(float(r['w']),9)) for r in map(json.loads,open('$G/g_grid.jsonl'))}
new=[l for l in open('$G/need9.txt') if tuple(round(float(x),9) for x in l.split(',')) not in done]
open('$G/list.txt','a').writelines(new)"
  [ -s $G/list.txt ] || break
  echo "== area 9 pass 3 round $round: $(wc -l < $G/list.txt) points $(date -u +%H:%M:%S)"
  $PY third_zero.py points $T0 --list=$G/list.txt --out=$G/g_grid.jsonl --dir=$G/pts --procs=4 --cpu_limit=400 --max_move=0.05 --rho=0.12 --M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20
  echo "points exit $?"
done
echo "== done area 9 pass 3 $(date -u +%H:%M:%S)"
