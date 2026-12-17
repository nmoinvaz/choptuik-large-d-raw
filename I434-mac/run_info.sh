#!/bin/sh
# I434-mac information runs (not in the criteria): U0, the fitted family itself, planted at its own w_nat (shift ~0),
# so its sigma are the fit's (within the fit error of the data), with no noise. Run from solver/independent_second_zero.
# $1: a directory holding I203-mac/v2's real.json; then pairs KIND W_NAT.
PY=/Users/nathan/venv-314/bin/python
OUT=/Users/nathan/Source/raw-i434/I434-mac
export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4 OPENBLAS_NUM_THREADS=4
R="$1/real.json"; shift
while [ $# -ge 2 ]; do
  K=$1; WN=$2; shift 2
  nice -n 10 $PY -I -W ignore second_zero.py planted --family $K --wp $WN --noise 0 --seeds 1 --out $OUT/U0_$K.json > $OUT/U0_${K}_stdout.txt 2>&1
  echo "U0 $K (information) exit $?" >> $OUT/exits.txt
  $PY -I spread_verdict.py "$R" $OUT/U0_$K.json > $OUT/verdict_U0_$K.txt 2>&1
  echo "verdict U0 $K (information) exit $?" >> $OUT/exits.txt
done
