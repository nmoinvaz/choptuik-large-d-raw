#!/bin/bash
# the M = 1 control, then the unmutated run and the three mutations on the short path u* = 0.0072, z1 = 4.524881427043898e-3 against the
# author's tube_x1.json (exit codes: unmutated 0, mutated 1), then the mutations of check and p4
cd ~/w364t/solver/proof
RAW=~/choptuik-large-d-raw/I364-labrev-sprite
AUTH=~/choptuik-large-d-raw/I364-labelflow-sprite
PY="nice -n 10 $HOME/venv/bin/python j1_labelflow_M3_rev.py"
$PY flow --M=1 --ustar=0.00919681 --z1=0.0005 --rp=0.141 --control=b5_labelflow_path_u0.00919681.json --json=$RAW/rev_M1_control.json > $RAW/rev_M1_control.log 2>&1; echo "M1 control exit $?" >> $RAW/exit_codes_run.txt
for m in none dropP stiff gen; do
  if [ $m = none ]; then MU=""; else MU="--mutate=$m"; fi
  $PY flow --M=3 --ustar=0.0072 --z1=4.524881427043898e-3 --compare=$AUTH/tube_x1.json $MU > $RAW/mut_$m.log 2>&1; echo "short path mutate=$m exit $?" >> $RAW/exit_codes_run.txt
done
