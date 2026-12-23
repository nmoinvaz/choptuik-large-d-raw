#!/bin/bash
# every run quoted in proof/J1_flow_M3_review.md, with the final j1_labelflow_M3_rev.py; at most 4 processes at a time
cd ~/w364t/solver/proof
RAW=~/choptuik-large-d-raw/I364-labrev-sprite
AUTH=~/choptuik-large-d-raw/I364-labelflow-sprite
PY="nice -n 10 $HOME/venv/bin/python j1_labelflow_M3_rev.py"
Z1=5.042898757493765e-4
# batch A: the points and the flow from z1 = 1e-4
for u in 0.00855 0.0072 0.0045; do
  ( $PY flow --M=3 --ustar=$u --z1=$Z1 --piece_far=0.01 --U_far=1900 --compare=$AUTH/lf_M3_u$u.json --json=$RAW/rev_M3_u$u.json > $RAW/rev_M3_u$u.log 2>&1; echo "point u*=$u exit $?" >> $RAW/exit_codes_run.txt ) &
done
( $PY flow --M=3 --ustar=0.00855 --z1=1e-4 --h=10 --ratio=0.05 --piece_far=0.05 --U_far=9000 --json=$RAW/rev_M3_u0.00855_z1_1e-4.json > $RAW/rev_M3_u0.00855_z1_1e-4.log 2>&1; echo "z1=1e-4 exit $?" >> $RAW/exit_codes_run.txt ) &
wait
# batch B: the boxes (tube of the centre times 1e5 / 1e7), the sensitivity test, the M = 1 control, the mutations
( $PY flow --M=3 --ustar=0.00855 --z1=$Z1 --box=1e-9 --tubefac=1e5 --piece_far=0.01 --U_far=1900 --compare=$AUTH/lf_M3_u0.00855_box1e-9.json --json=$RAW/rev_M3_u0.00855_box1e-9.json > $RAW/rev_M3_u0.00855_box1e-9.log 2>&1; echo "box 1e-9 exit $?" >> $RAW/exit_codes_run.txt ) &
( $PY flow --M=3 --ustar=0.00855 --z1=$Z1 --box=1e-7 --tubefac=1e7 --piece_far=0.01 --U_far=1900 --compare=$AUTH/lf_M3_u0.00855_box1e-7.json --json=$RAW/rev_M3_u0.00855_box1e-7.json > $RAW/rev_M3_u0.00855_box1e-7.log 2>&1; echo "box 1e-7 exit $?" >> $RAW/exit_codes_run.txt ) &
bash $RAW/run_sens.sh &
bash $RAW/run_mut.sh &
wait
echo finished >> $RAW/exit_codes_run.txt
