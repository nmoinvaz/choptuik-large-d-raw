#!/bin/bash
# Stage A of #1232 (criteria.md A7), N 32, path P2: 10+2i along Im D = 2 to 2.5+2i, then the descent at Re D = 2.5 to real D.
# One thread, nice 10. Writes the Delta_ref of each solve into its state (march_path.py).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chainA_N32_start.txt
$R $C/march_path.py $S/inputs/march_N32_plain_adaptive_D10_+2.npz $S/march --tag A_N32_P2 \
   --path 5+2i,3.5+2i,3+2i,2.5+2i > $S/logs/A_N32_P2_reach.log 2>&1
echo "reach exit $?" >> $S/logs/A_N32_P2_reach.log
if grep -q "^DONE" $S/logs/A_N32_P2_reach.log; then
  $R $C/march_path.py $S/march/pts_A_N32_P2/D2.500000_+2.000000.npz $S/march --tag A_N32_P2_x2.5 \
     --path 2.5+1i,2.5+0.5i,2.5+0.25i,2.5+0.125i,2.5+0.0625i,2.5+0.03125i,2.5+0i > $S/logs/A_N32_P2_x2.5_descent.log 2>&1
  echo "descent exit $?" >> $S/logs/A_N32_P2_x2.5_descent.log
fi
date -u '+%F %H:%M:%S end' > chainA_N32_end.txt
