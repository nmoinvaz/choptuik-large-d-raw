#!/bin/bash
# Part 3: the label flow over the box with the proved tube (--tubefac = rho_box / rho_centre rounded up, from tube_M3_<b>.json)
cd ~/w364u/solver/proof
RAW=~/rawwt364u/I364-tubebox-sprite
AUTH=~/choptuik-large-d-raw/I364-labelflow-sprite
PY="nice -n 10 $HOME/venv/bin/python j1_labelflow_M3_rev.py"
Z1=5.042898757493765e-4
( $PY flow --M=3 --ustar=0.00855 --z1=$Z1 --box=1e-9 --tubefac=5781 --piece_far=0.01 --U_far=1900 --compare=$AUTH/lf_M3_u0.00855_box1e-9.json --json=$RAW/flow_M3_u0.00855_box1e-9.json > $RAW/flow_M3_u0.00855_box1e-9.log 2>&1; echo "flow box 1e-9 tubefac 5781 exit $?" >> $RAW/exit_codes.txt ) &
( $PY flow --M=3 --ustar=0.00855 --z1=$Z1 --box=1e-7 --tubefac=578000 --piece_far=0.01 --U_far=1900 --compare=$AUTH/lf_M3_u0.00855_box1e-7.json --json=$RAW/flow_M3_u0.00855_box1e-7.json > $RAW/flow_M3_u0.00855_box1e-7.log 2>&1; echo "flow box 1e-7 tubefac 578000 exit $?" >> $RAW/exit_codes.txt ) &
wait
