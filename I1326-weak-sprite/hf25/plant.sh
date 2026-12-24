#!/bin/bash
# a zero planted at $1 in area 3's values: the midpoints its cells ask for are computed until it is counted; then without the plant
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
PY="nice -n 10 $HOME/venv/bin/python"; G=$HOME/hf25/gap3; Q=$HOME/hf25/plant; mkdir -p $Q/pts; cd ~/whf/solver/inner_stokes; touch $Q/g.jsonl
C="third_zero.py cells --grid=$G/g_grid.jsonl --grid=$Q/g.jsonl --A=0.25,0.1,15 --w=1.05,0.1,16 --plant=$1 --expect=1 --cells=$Q/cells.csv"
for round in 1 2 3 4; do
  $PY $C --need=$Q/need.txt > $Q/c.txt 2>&1; rc=$?; echo "== round $round rc $rc $(tail -1 $Q/c.txt | cut -c1-160) $(grep ZERO $Q/cells.csv | cut -d, -f1-7 | tr '\n' ' ') need $(wc -l < $Q/need.txt) $(date -u +%H:%M:%S)"
  [ -s $Q/need.txt ] || break
  $PY third_zero.py points --grid=$HOME/hf/pil/seed0.jsonl --grid=$G/g_grid.jsonl --grid=$Q/g.jsonl --list=$Q/need.txt --out=$Q/g.jsonl --dir=$Q/pts --procs=3 --max_move=0.05 --rho=0.12 --M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20 | tail -1
done
$PY $C --mutate=noplant > $Q/n.txt 2>&1; echo "noplant rc $? $(tail -1 $Q/n.txt | cut -c1-120)"
echo "== done plant $1"
