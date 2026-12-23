#!/bin/bash
# sensitivity of the raw label matrix at u* = 0.00855 (the long path, panels of 4 in U) to a shift of 1e-7 in one parameter; the centre is
# tail/rev_M3_u0.00855_h4_tail.json (same settings), the box runs rev_M3_u0.00855_box1e-7.json
cd ~/w364t/solver/proof
RAW=~/choptuik-large-d-raw/I364-labrev-sprite
PY="nice -n 10 $HOME/venv/bin/python j1_labelflow_M3_rev.py"
mkdir -p $RAW/sens_long
X0=(2.726475886 1.015603095 0.144419478488 0.011087425887)
for k in 0 1 2 3; do
  X=("${X0[@]}")
  X[$k]=$(python3 -c "from decimal import Decimal as D; print(D('${X0[$k]}')+D('1e-7'))")
  $PY flow --M=3 --ustar=0.00855 --z1=5.042898757493765e-4 --h=4 --ratio=0.05 --x=${X[0]},${X[1]},${X[2]},${X[3]} --json=$RAW/sens_long/pt_d1e-7_k$k.json > $RAW/sens_long/pt_d1e-7_k$k.log 2>&1
done
pts=$(ls $RAW/sens_long/pt_d1e-7_k*.json | tr '\n' ',' | sed 's/,$//')
$PY sens --M=3 --box=$RAW/rev_M3_u0.00855_box1e-7.json --centre=$RAW/tail/rev_M3_u0.00855_h4_tail.json --pts=$pts > $RAW/sens_long/sens_1e-7.log 2>&1; echo "sens_long 1e-7 exit $?" >> $RAW/exit_codes_run.txt
