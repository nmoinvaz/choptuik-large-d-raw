#!/bin/bash
# #1272 M = 5 with hier_nb (numba, --pretune) at radius 0.15: the second zero and the known zero (stored 2.718579189, 0.999228403
# at radius 0.2), each from its converged M = 3 zero, so the control takes the same path
S=<g3>
PY=$HOME/venv-i1021nb/bin/python
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
echo "m5nb start $(date -u '+%H:%M') commit $(git rev-parse --short=9 HEAD)" >> $S/progress.txt
timeout 10800 nice -n 10 $PY -u hier_nb.py 5 3.770595534 1.128593739 --x=0.28036625,0.010353507 --seed=$S/sigF_w1.10_K45_J1500_p1280_phys.json --xi1=0.15 --pretune --schur --procs 2 --verbose=2 > $S/m5nb_zero2.log 2>&1 &
P1=$!
timeout 10800 nice -n 10 $PY -u hier_nb.py 5 2.726475886 1.015603095 --x=0.144419478,0.011087426 --xi1=0.15 --pretune --schur --procs 2 --verbose=2 > $S/m5nb_control.log 2>&1 &
P2=$!
wait $P1; echo "m5nb zero2 rc $? $(date -u +%H:%M)" >> $S/progress.txt
wait $P2; echo "m5nb control rc $? $(date -u +%H:%M)" >> $S/progress.txt
