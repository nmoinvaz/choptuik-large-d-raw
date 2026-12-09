#!/bin/bash
# C4 of #1232 Stage A (criteria.md A7): Cauchy-Riemann at the near-axis on-cut point 2.5+0.125i, then its control with --mutate conj,
# which must exit 1. N 32, one thread, h 0.02 (the stencil stays at Im D >= 0.105).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chainA_C4_start.txt
F=$S/march/pts_A_N32_P2_x2.5/D2.500000_+0.125000.npz
$R $C/check_cr.py $F $S/march --tag A_C4_N32 > $S/logs/A_C4_N32.log 2>&1; echo "check_cr exit $?" >> $S/logs/A_C4_N32.log
$R $C/check_cr.py $F $S/march --tag A_C4_N32_mutconj --mutate conj > $S/logs/A_C4_N32_mutconj.log 2>&1; echo "control exit $?" >> $S/logs/A_C4_N32_mutconj.log
date -u '+%F %H:%M:%S end' > chainA_C4_end.txt
