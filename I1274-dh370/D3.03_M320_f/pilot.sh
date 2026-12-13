#!/bin/bash
# pilot.sh: the D 3.03 M 320 re-solve on a fresh plan
source ~/Source/venv-1274m/bin/activate
cd ~/Source/choptuik-1274m
F=~/Source/choptuik-large-d-raw/I1274-dh370/D3.03_M320_f
date -u '+%F %T pilot start'
/usr/bin/time -v nice -n 10 python3 hp/i1153/pilot.py ~/Source/i1274-dh370-work/states/p5y_D3.0300_M320.npz $F --replan --replan_all --A 2.5e-3 --tag p5yf --threads 6 --it_max 4 --stall 2 --stall_factor 0.5 > $F/pilot.log 2>&1
echo "pilot exit $?"; date -u '+%F %T pilot end'
