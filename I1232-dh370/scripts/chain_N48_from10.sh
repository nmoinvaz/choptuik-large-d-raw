#!/bin/bash
# N 48 fallback chain of #1232 (criteria.md, Pilot): the re-solve at 5+1i did not reach the floor, so march the stored
# 10+1i N 48 state down to 5+1i, then to 2.9+1i and 2.5+1i, with the Im legs at 2.9 and 2.5. One thread, nice 10.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chain_N48c_start.txt
$R $C/march_cut.py $S/inputs/march_N48_plain_adaptive_D10_+1.npz $S/march --tag N48_cut --xs 5,2.9,2.5 --im_xs 2.9,2.5 > $S/logs/march_N48_cut.log 2>&1
echo "march exit $?" >> $S/logs/march_N48_cut.log
date -u '+%F %H:%M:%S end' > chain_N48c_end.txt
