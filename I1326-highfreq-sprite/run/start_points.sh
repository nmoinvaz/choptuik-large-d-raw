#!/bin/bash
# usage: start_points.sh NAME LIST GRIDDIR PROCS [extra seed grid]
cd ~/w1326hf/solver/inner_stokes; export OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
R=~/out1326hf/raw/I1326-highfreq-sprite
NAME=$1; LIST=$2; D=$3; PROCS=$4; shift 4
SEEDS="--seed=$R/seed3/g_grid.jsonl"; for s in "$@"; do SEEDS="$SEEDS --seed=$s"; done
exec nice -n 10 ~/venv/bin/python hf_points.py run $SEEDS --grid=$R/$D/g_grid.jsonl --list=$LIST --dir=$R/$D/pts --procs=$PROCS --cpu_limit=${CPU:-360} --M=3 --rho=0.12 --prec=128 --num_tol=1e-22 --num_n=20 --h_lin=1e30 --num_rate=1e12
