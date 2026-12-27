#!/bin/bash
# usage: bash scanr.sh STATE DELTA LAMBDA_HI THREADS OUT : det M on real rates, lambda 1.0 to HI in steps of 0.05
cd /home/nathan/Source/out-1331rates
export RAYON_NUM_THREADS=$4 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
read A B N < <(python3 -c "import math,sys;d=float(sys.argv[1]);h=float(sys.argv[2]);n=round((h-1)/0.05)+1;print(1.0*d/(4*math.pi),h*d/(4*math.pi),n)" $2 $3)
echo "== scan $1 rate $A $B $N $(date -u +%T)" > $5
nice -n 12 target/quick/rtshoot modes $1 --scan=$A,$B,$N >> $5 2>&1; echo "rc $? $(date -u +%T)" >> $5
