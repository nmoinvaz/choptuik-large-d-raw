#!/bin/bash
cd ~/wshiftrev/solver/inner_conv
for m in sign sigma coef gauge shift; do
  ( ulimit -v 3000000; nice -n 10 ~/venv/bin/python mode_shift_review.py prop --mutate=$m > ~/outshiftrev/mut_prop_$m.log 2>&1 ); echo "prop --mutate=$m exit $?" >> ~/outshiftrev/mut_prop.txt
done
