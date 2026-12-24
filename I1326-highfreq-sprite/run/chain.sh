#!/bin/bash
# usage: chain.sh DIR LIST  (one point at a time, in the list's order, each from the nearest valued point)
cd ~/w1326hf/solver/inner_stokes; R=~/out1326hf/raw/I1326-highfreq-sprite
export OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
nice -n 10 ~/venv/bin/python third_zero.py points --seed=$R/seed3/g_grid.jsonl --grid=$R/$1/g_grid.jsonl --list=$2 --out=$R/$1/g_grid.jsonl --dir=$R/$1/pts --procs=1 --ordered=1 --cpu_limit=900 --max_move=0.05 --rho=0.12 --M=3 --h_lin=1e30 --prec=128 --num_tol=1e-22 --num_n=20 --num_rate=1e30
