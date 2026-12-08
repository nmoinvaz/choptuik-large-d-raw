#!/bin/bash
# real-axis solves at Re D 5 for the offsets of the Re D 5 legs: N 32 at D 5; N 48 at D 5.09375 (its leg's last point), then D 5
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd ~/Source/i1225-dh370-work
date -u '+%F %H:%M' > chain10_start.txt
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
SC=/home/nathan/Source/choptuik-1225/solver/complexd/march_imD.py
ST=/home/nathan/Source/i1225-raw-stage/I1225-dh370
A="--adaptive 1 --grow_its 5 --h_re 0.25"
$R $SC $ST/states/base_N32_D10.npz $ST/march $A --real_to 5 --dref 3.2 --tag N32_real_to5 > real_N32_5.log 2>&1
date -u '+%F %H:%M' > chain10_mid1.txt
$R $SC $ST/states/base_N48_D10.npz $ST/march $A --real_to 5.09375 --dref 3.17 --tag N48_real_to5.09375 > real_N48_5.09375.log 2>&1
date -u '+%F %H:%M' > chain10_mid2.txt
S=$(ls $ST/march/march_N48_real_to5.09375_D5.09375_+0.npz 2>/dev/null)
[ -n "$S" ] && $R $SC $S $ST/march $A --real_to 5 --dref 3.2 --tag N48_real_to5 > real_N48_5.log 2>&1
date -u '+%F %H:%M' > chain10_end.txt
