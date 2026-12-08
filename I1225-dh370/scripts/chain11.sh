#!/bin/bash
# step 2 check (dss_c against dss.py) at the real-axis solves at Re D 5 and 5.09375, after chain10
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd ~/Source/i1225-dh370-work
while [ ! -f chain10_end.txt ]; do sleep 10; done
date -u '+%F %H:%M' > chain11_start.txt
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
C=/home/nathan/Source/choptuik-1225/solver/complexd/check_real_axis.py
M=/home/nathan/Source/i1225-raw-stage/I1225-dh370/march
$R $C $M/march_N32_real_to5_D5_+0.npz > check_real_N32_D5.log 2>&1
$R $C $M/march_N32_real_to5_D5_+0.npz --control > check_real_N32_D5_control.log 2>&1
$R $C $M/march_N48_real_to5_D5_+0.npz > check_real_N48_D5.log 2>&1
$R $C $M/march_N48_real_to5.09375_D5.09375_+0.npz > check_real_N48_D5.09375.log 2>&1
date -u '+%F %H:%M' > chain11_end.txt
