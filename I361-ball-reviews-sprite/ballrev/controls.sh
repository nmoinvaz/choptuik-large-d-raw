#!/bin/bash
# runs every command of review_mode_ball.py with its mutation; prints "cmd | exit | decisive line"
cd ~/wballrev/solver/inner_conv; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; C=~/in361b/centre_36_m131.json; PY=~/venv/bin/python
run() { out=$(ulimit -v 4500000; nice -n 10 "$@" 2>&1); rc=$?; echo "$* | exit $rc | $(echo "$out" | grep -E 'PASS|FAIL' | tail -1)"; }
T=$HOME/outballrev/theirs/J8_N20_K32; M=$HOME/outballrev/mine/M_J8_N20.txt
run $PY review_mode_ball.py planted
run $PY review_mode_ball.py planted --mutate=halveR
run $PY review_mode_ball.py taylor $C --J=8 --N=20 --m=24
run $PY review_mode_ball.py taylor $C --J=8 --N=20 --m=24 --mutate=norem
run $PY review_mode_ball.py head $C --J=8 --N=20 --K=32 --m=44 --prec=160 --theirs=$T --theirsK=32 --want=8
run $PY review_mode_ball.py head $C --J=8 --N=20 --K=32 --m=44 --prec=160 --theirs=$T --theirsK=32 --want=8 --mutate=dropentry
run $PY review_mode_ball.py head $C --J=8 --N=20 --K=32 --m=44 --prec=160 --theirs=$T --theirsK=32 --want=8 --mutate=halveR
run $PY review_mode_ball.py head $C --J=8 --N=20 --K=32 --m=44 --prec=160 --load=$M --want=8 --mutate=circle
run $PY review_mode_ball.py majorants $C
run $PY review_mode_ball.py majorants $C --mutate=majorants
run $PY review_mode_ball.py omega $C --J=40
run $PY review_mode_ball.py omega $C --J=40 --mutate=scale
run $PY review_mode_ball.py slack $C --J=80
run $PY review_mode_ball.py slack $C --J=80 --mutate=nodl
