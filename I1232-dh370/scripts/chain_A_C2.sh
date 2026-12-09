#!/bin/bash
# C2 of #1232 Stage A (criteria.md A7): the descent at x_t from the mirrored x_t + 1i state, in the lower half plane, and its control with
# --mutate conj. N 32, one thread each, run in turn. Needs the upper descent's state at 2.5+1i.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chainA_C2_start.txt
for m in "" "--mutate conj"; do
  tag=A_C2_N32${m:+_mutconj}
  $R $C/march_path.py $S/march/pts_A_N32_P2_x2.5/D2.500000_+1.000000.npz $S/march --tag $tag --conj_state 1 $m \
     --path 2.5-0.5i,2.5-0.25i,2.5-0.125i,2.5-0.0625i,2.5-0.03125i,2.5-0i > $S/logs/${tag}_descent.log 2>&1
  echo "descent exit $?" >> $S/logs/${tag}_descent.log
done
date -u '+%F %H:%M:%S end' > chainA_C2_end.txt
