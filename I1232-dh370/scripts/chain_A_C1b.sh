#!/bin/bash
# C1b (criteria.md A14): the descent of A_C1 from the reverse march's 5+1i state (on the continuation of the real solution), cut 1e-9 (a) and cut 1e-5 (b).
# N 32, one thread.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chainA_C1b_start.txt
for v in a:1e-9 b:1e-5; do
  t=${v%%:*}; c=${v##*:}
  $R $C/march_path.py $S/march/pts_A_C1up_N32/D5.000000_+1.000000.npz $S/march --tag A_C1b${t}_N32 --cut $c \
     --path 5+0.5i,5+0.25i,5+0.125i,5+0.0625i,5+0.03125i,5+0i > $S/logs/A_C1b${t}_N32_descent.log 2>&1
  echo "descent exit $?" >> $S/logs/A_C1b${t}_N32_descent.log
done
date -u '+%F %H:%M:%S end' > chainA_C1b_end.txt
