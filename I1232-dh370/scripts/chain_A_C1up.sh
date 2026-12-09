#!/bin/bash
# C1 diagnosis of #1232 Stage A: from the real solution at D = 5 (Delta_ref 3.2) up the line Re D = 5 to 5+1i, the reverse of the descent.
# Compares with the descent's states and with the 5+1i state (criteria.md A12). N 32, one thread.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
$R $C/march_path.py $S/inputs/march_N32_real_to5_D5_+0.npz $S/march --tag A_C1up_N32 --h_im 0.0625 --h0 0.03125 \
   --path 5+0.03125i,5+0.0625i,5+0.125i,5+0.25i,5+0.5i,5+0.75i,5+1i > $S/logs/A_C1up_N32.log 2>&1
echo "exit $?" >> $S/logs/A_C1up_N32.log
