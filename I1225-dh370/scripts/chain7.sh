#!/bin/bash
# the Im march at N = 64 (N' solves at Im D 0.25, 0.5, 1, 2), then the real offset at 5.09375
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd ~/Source/i1225-dh370-work
date -u '+%F %H:%M' > chain7_start.txt
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
$R /home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N64_D10.npz /home/nathan/Source/i1225-raw-stage/I1225-dh370/march --adaptive 1 --h_im 0.125 --which im --tag N64_plain_adaptive > march_N64_plain_adaptive.log 2>&1
M="/home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N48_D10.npz /home/nathan/Source/i1225-raw-stage/I1225-dh370/march --adaptive 1 --grow_its 5 --h_re 0.25"
$R $M --real_to 5.09375 --dref 3.17 --tag N48_real_to5.09375 > real_5.09375.log 2>&1
date -u '+%F %H:%M' > chain7_end.txt
