#!/bin/bash
# C1 of #1232 Stage A (criteria.md A7): at real D = 5 > 3 the descent from 5+1i returns the real solution. N 32, one thread.
# The state at 5+1i is the pilot's with its Delta_ref set to 3.2, the value its solve used (the saved one was the frozen 2.521).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
cd /home/nathan/Source/i1232-dh370-work
date -u '+%F %H:%M:%S' > chainA_C1_start.txt
$R $C/march_path.py $S/inputs/march_N32_re5_D5_+1_dref3.2.npz $S/march --tag A_C1_N32 \
   --path 5+0.5i,5+0.25i,5+0.125i,5+0.0625i,5+0.03125i,5+0i > $S/logs/A_C1_N32_descent.log 2>&1
echo "descent exit $?" >> $S/logs/A_C1_N32_descent.log
F=$S/march/pts_A_C1_N32/D5.000000_+0.000000.npz
if [ -f $F ]; then
  $R $C/check_real_axis.py $F > $S/logs/A_C1_check_real_axis.log 2>&1; echo "check_real_axis exit $?" >> $S/logs/A_C1_check_real_axis.log
  $R $C/check_real_axis.py $F --control > $S/logs/A_C1_check_real_axis_control.log 2>&1; echo "control exit $?" >> $S/logs/A_C1_check_real_axis_control.log
fi
date -u '+%F %H:%M:%S end' > chainA_C1_end.txt
