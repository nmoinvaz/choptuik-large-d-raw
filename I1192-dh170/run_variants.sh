#!/bin/bash
# the two B3 variants at kf 13 (PLAN4.md): 1e-17 now, 5e-15 once the check_numbers run (PID $1) ends
F=$HOME/Source/choptuik-large-d-raw/I1192-dh170
cd $F || exit 1
bash run_kf.sh pl13_1e-17_D40 ../states_kf/k13_D40/up7_D40.0201_full.npz 13 1e-17 > run_pl13_1e-17_D40.log 2>&1 &
while kill -0 "$1" 2>/dev/null; do sleep 5; done
bash run_kf.sh pl13_5e-15_D40 ../states_kf/k13_D40/up7_D40.0201_full.npz 13 5e-15 > run_pl13_5e-15_D40.log 2>&1
wait
