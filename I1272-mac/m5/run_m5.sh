#!/bin/bash
# #1272 M = 5: the second zero from its M = 3 zero, and the known zero as the same-session control (stored 2.718579, 0.999228)
S=<g3>
PY=$HOME/Source/venv-md720/bin/python
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
echo "m5 start $(date -u '+%H:%M') commit $(git rev-parse --short=9 HEAD)" >> $S/progress.txt
timeout 10800 nice -n 10 $PY -u hier.py 5 3.770595 1.128592 --x=0.280366556,0.010353517 --seed=$S/sigF_w1.10_K45_J1500_p1280_phys.json --schur --procs 2 --verbose=2 > $S/m5_zero2.log 2>&1 &
P1=$!
timeout 10800 nice -n 10 $PY -u hier.py 5 2.726476 1.015603 --schur --procs 2 --verbose=2 > $S/m5_control.log 2>&1 &
P2=$!
wait $P1; echo "m5 zero2 rc $? $(date -u +%H:%M)" >> $S/progress.txt
wait $P2; echo "m5 control rc $? $(date -u +%H:%M)" >> $S/progress.txt
