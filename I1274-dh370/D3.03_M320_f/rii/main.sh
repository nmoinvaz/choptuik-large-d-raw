#!/bin/bash
# main.sh: the one-Newton-step run on the call-2 state, valley layout (D 3.03 M 320)
source ~/Source/venv-1274m/bin/activate
cd ~/Source/choptuik-1274m
F=~/Source/choptuik-large-d-raw/I1274-dh370/D3.03_M320_f/rii
date -u '+%F %T main start'
/usr/bin/time -v nice -n 10 timeout 48h python3 hp/i1274/rii.py $F/run.jsonl ~/Source/i1274-dh370-work/states/p5yf_call2.npz --sigma 7.01982603124736 --tilt --storage block --plan stored --max_it 16 --tol 1e-15 --newton 1 --compare --save $F/p5yf_call2_newton.npz --threads 6 > $F/run.log 2>&1
echo "main exit $?"; date -u '+%F %T main end'
