#!/bin/bash
cd ~/wballrev/solver/inner_conv; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; C=~/in361b/centre_36_m131.json; PY=~/venv/bin/python
OUT=~/outballrev/controls2.log
run() { out=$(ulimit -v 1300000; nice -n 10 "$@" 2>&1); rc=$?; echo "$* | exit $rc | $(echo "$out" | grep -E 'PASS|FAIL' | tail -1)" >> $OUT; }
run $PY review_mode_ball.py taylor $C --J=8 --N=20 --m=24
run $PY review_mode_ball.py taylor $C --J=8 --N=20 --m=24 --mutate=norem
run $PY review_mode_ball.py majorants $C --csv=$HOME/outballrev/mine/majorants_final.csv
run $PY review_mode_ball.py majorants $C --mutate=majorants
run $PY review_mode_ball.py omega $C --J=40 --csv=$HOME/outballrev/mine/omega_final.csv
run $PY review_mode_ball.py omega $C --J=80 --csv=$HOME/outballrev/mine/omega_final.csv
run $PY review_mode_ball.py omega $C --J=40 --mutate=scale
run $PY review_mode_ball.py slack $C --J=80 --cache=$HOME/outballrev/float/cache80.npz --out=$HOME/outballrev/float/cache80_sl_exact.npz --csv=$HOME/outballrev/mine/slack_final.csv
run $PY review_mode_ball.py slack $C --J=80 --mutate=nodl
echo done >> $OUT
