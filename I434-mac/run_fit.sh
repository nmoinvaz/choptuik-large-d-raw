#!/bin/sh
# I434-mac: fit each family node by node (fit_rich.py), then the full-precision fit check and its control C1
# (rich_family.py check, then --mutate=wrong_node). Run from solver/independent_second_zero of the code checkout.
# $1: a directory holding I82-win2's three sigF_*.json; $2...: the kinds (arc3 cubic arc2).
PY=/Users/nathan/venv-314/bin/python
OUT=/Users/nathan/Source/raw-i434/I434-mac
export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4 OPENBLAS_NUM_THREADS=4
D="$1"; shift
for K in "$@"; do
  nice -n 10 $PY -I -W ignore fit_rich.py $K "$D" --starts 40 --seed 7 > $OUT/fit_$K.txt 2>&1
  echo "fit $K exit $?" >> $OUT/exits.txt
  cp rich_fit_$K.json $OUT/
  nice -n 10 $PY -I -W ignore rich_family.py check --kind $K --data "$D" > $OUT/check_$K.txt 2>&1
  echo "check $K exit $? (0 = fit within 1e-5 at every node)" >> $OUT/exits.txt
  nice -n 10 $PY -I -W ignore rich_family.py check --kind $K --data "$D" --mutate=wrong_node > $OUT/C1_wrong_node_$K.txt 2>&1
  echo "C1 $K exit $? (1 = the mutation fired)" >> $OUT/exits.txt
done
