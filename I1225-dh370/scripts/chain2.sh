#!/bin/bash
# after the running real-axis solve: the real offset at the re20 leg's last point, the N' = 72 solves, the shifted march
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
while kill -0 1760384 2>/dev/null; do sleep 15; done
cd ~/Source/i1225-dh370-work
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
$R /home/nathan/Source/choptuik-1225/solver/complexd/real_axis_march.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N48_D10.npz 13.53125 /home/nathan/Source/i1225-raw-stage/I1225-dh370/states --dref 2.31 > real_13.53125.log 2>&1
$R /home/nathan/Source/choptuik-1225/solver/complexd/refine_c.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/march/march_N48_plain_adaptive_D10_+1.npz 72 /home/nathan/Source/i1225-raw-stage/I1225-dh370/march > refine_72_10_1.log 2>&1
$R /home/nathan/Source/choptuik-1225/solver/complexd/refine_c.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/march/march_N48_plain_adaptive_D10_+2.npz 72 /home/nathan/Source/i1225-raw-stage/I1225-dh370/march > refine_72_10_2.log 2>&1
$R /home/nathan/Source/choptuik-1225/solver/complexd/refine_c.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N48_D10.npz 72 /home/nathan/Source/i1225-raw-stage/I1225-dh370/march > refine_72_10_0.log 2>&1
$R /home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py /home/nathan/Source/i1225-raw-stage/I1225-dh370/states/base_N48_D10.npz /home/nathan/Source/i1225-raw-stage/I1225-dh370/march --shifted 1 --adaptive 1 --which im > march_N48_shifted_adaptive.log 2>&1
date -u '+%F %H:%M' > chain_end.txt
