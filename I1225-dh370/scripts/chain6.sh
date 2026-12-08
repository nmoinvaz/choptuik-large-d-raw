#!/bin/bash
# the real state at N = 72, then the Im march at N = 72 (the N' = 72 solves at Im D 0.25, 0.5, 1, 2), then the real offset at 5.09375
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd ~/Source/i1225-dh370-work
date -u '+%F %H:%M' > chain6_start.txt
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
$R /home/nathan/Source/choptuik-1225/solver/complexd/refine_c.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N48_D10.npz 72 /home/nathan/Source/i1225-raw-stage/I1225-dh370/march > refine_72_10_0.log 2>&1
$R /home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/march/refine_c_N72_D10_+0.npz /home/nathan/Source/i1225-raw-stage/I1225-dh370/march --adaptive 1 --h_im 0.125 --which im --tag N72_plain_adaptive > march_N72_plain_adaptive.log 2>&1
M="/home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N48_D10.npz /home/nathan/Source/i1225-raw-stage/I1225-dh370/march --adaptive 1 --grow_its 5 --h_re 0.25"
$R $M --real_to 5.09375 --dref 3.17 --tag N48_real_to5.09375 > real_5.09375.log 2>&1
date -u '+%F %H:%M' > chain6_end.txt
