#!/bin/bash
# N 32 pilot chain of #1232: march from the stored 5+1i state to 2.9+1i and 2.5+1i with the Im legs. One thread, nice 10.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chain_N32_start.txt
$R $C/march_cut.py $S/inputs/march_N32_plain_adaptive_re5_D5_+1.npz $S/march --tag N32_cut --xs 2.9,2.5 > $S/logs/march_N32_cut.log 2>&1
echo "march exit $?" >> $S/logs/march_N32_cut.log
date -u '+%F %H:%M:%S end' > chain_N32_end.txt
