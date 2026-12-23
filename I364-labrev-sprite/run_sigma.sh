#!/bin/bash
# the point runs again with pieces of 0.01 in U for U > 1000 (the sup of ||Theta|| sits at s = z1; coarse pieces of 0.25 add 0.006 to 0.013)
cd ~/w364t/solver/proof
RAW=~/choptuik-large-d-raw/I364-labrev-sprite
AUTH=~/choptuik-large-d-raw/I364-labelflow-sprite
PY="nice -n 10 $HOME/venv/bin/python j1_labelflow_M3_rev.py"
mkdir -p $RAW/sigma
for u in 0.00855 0.0072 0.0045; do
  ( $PY flow --M=3 --ustar=$u --z1=5.042898757493765e-4 --piece_far=0.01 --U_far=1000 --compare=$AUTH/lf_M3_u$u.json --json=$RAW/sigma/rev_M3_u$u.json > $RAW/sigma/rev_M3_u$u.log 2>&1; echo "sigma run u*=$u exit $?" >> $RAW/exit_codes_run.txt ) &
done
wait
