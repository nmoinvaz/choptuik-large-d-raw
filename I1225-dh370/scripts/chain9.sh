#!/bin/bash
# after the N = 32 Im march: its Re legs at Im D = 1, then the N = 32 real offsets at the legs' last points
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
while kill -0 1777899 2>/dev/null; do sleep 10; done
cd ~/Source/i1225-dh370-work
date -u '+%F %H:%M' > chain9_start.txt
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
M="/home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N32_D10.npz /home/nathan/Source/i1225-raw-stage/I1225-dh370/march --adaptive 1 --grow_its 5 --h_re 0.25 --start_state /home/nathan/Source/i1225-raw-stage/I1225-dh370/march/march_N32_plain_adaptive_D10_+1.npz"
$R $M --which re20 --tag N32_plain_adaptive_re20 > march_N32_plain_adaptive_re20.log 2>&1
$R $M --which re5 --tag N32_plain_adaptive_re5 > march_N32_plain_adaptive_re5.log 2>&1
date -u '+%F %H:%M' > chain9_end.txt
