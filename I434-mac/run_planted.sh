#!/bin/sh
# I434-mac: per family, Z0 (no noise, seed 1), its control C2 (--mutate_wshift 0.01), N14 (noise 1e-14, seeds 1-10),
# and the verdict on each (spread_verdict.py). Run from solver/independent_second_zero of the code checkout.
# $1: a directory holding I203-mac/v2's real.json; $2...: the kinds.
PY=/Users/nathan/venv-314/bin/python
OUT=/Users/nathan/Source/raw-i434/I434-mac
export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4 OPENBLAS_NUM_THREADS=4
R="$1/real.json"; shift
for K in "$@"; do
  nice -n 10 $PY -I -W ignore second_zero.py planted --family $K --wp 1.095 --noise 0 --seeds 1 --out $OUT/Z0_$K.json > $OUT/Z0_${K}_stdout.txt 2>&1
  echo "Z0 $K exit $? (0 = recovers its crossing within 0.005)" >> $OUT/exits.txt
  $PY -I spread_verdict.py "$R" $OUT/Z0_$K.json > $OUT/verdict_Z0_$K.txt 2>&1
  echo "verdict Z0 $K exit $? (0 = bar met, 2 = not met)" >> $OUT/exits.txt
  nice -n 10 $PY -I -W ignore second_zero.py planted --family $K --wp 1.095 --noise 0 --seeds 1 --mutate_wshift 0.01 --out $OUT/C2_wshift0.01_$K.json > $OUT/C2_wshift0.01_${K}_stdout.txt 2>&1
  echo "C2 $K exit $? (1 = the mutation fired)" >> $OUT/exits.txt
done
for K in "$@"; do
  nice -n 10 $PY -I -W ignore second_zero.py planted --family $K --wp 1.095 --noise 1e-14 --seeds 1,2,3,4,5,6,7,8,9,10 --out $OUT/N14_$K.json > $OUT/N14_${K}_stdout.txt 2>&1
  echo "N14 $K exit $?" >> $OUT/exits.txt
  $PY -I spread_verdict.py "$R" $OUT/N14_$K.json > $OUT/verdict_N14_$K.txt 2>&1
  echo "verdict N14 $K exit $? (0 = bar met, 2 = not met)" >> $OUT/exits.txt
done
