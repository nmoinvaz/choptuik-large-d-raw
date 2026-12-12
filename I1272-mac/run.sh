#!/bin/bash
# #1272 M = 3 pilot: the known zero's control, then the candidate second zero from the K 45 seeds at w/w_inf 1.10
S=<scratch>
PY=$HOME/Source/venv-md720/bin/python
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
echo "start $(date -u '+%Y-%m-%d %H:%M') commit $(git rev-parse --short=9 HEAD)" > $S/progress.txt
timeout 3600 nice -n 10 $PY -u hier.py 3 2.726 1.0156 --procs 2 --verbose=2 > $S/m3_control.log 2>&1
echo "control rc $? $(date -u +%H:%M)" >> $S/progress.txt
timeout 5400 nice -n 10 $PY -u hier.py 3 3.67 1.0989 --seed=$S/sigF_w1.10_K45_J1500_p1280_phys.json --procs 2 --verbose=2 > $S/m3_candidate.log 2>&1
echo "candidate rc $? $(date -u +%H:%M)" >> $S/progress.txt
