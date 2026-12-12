#!/bin/bash
# one fixed-(A, w) M = 3 solve: prints "A w Re(r_1) Im(r_1) |F3/F1| r_3"
S=<scratch>
cd $HOME/Source/choptuik-large-d/solver/inner_stokes || exit 2
L=$(timeout 300 nice -n 10 $HOME/Source/venv-md720/bin/python -u hier.py 3 $1 $2 --fixA --seed=$S/sigF_w1.10_K45_J1500_p1280_phys.json --procs 1 2>&1)
echo "$L" > $S/grid/A$1_w$2.log
R=$(echo "$L" | grep "FIXED-A" | sed -E 's/.*r_1 ([-+][0-9.e+-]+)([-+][0-9.e+-]+)i.*/\1 \2/')
F=$(echo "$L" | grep "F_3/F_1" | sed -E 's/.*\|\.\| ([0-9.]+).*r_3 ([0-9.e+-]+).*/\1 \2/')
echo "$1 $2 ${R:-nan nan} ${F:-nan nan}"
