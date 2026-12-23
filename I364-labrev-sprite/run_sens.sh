#!/bin/bash
# sensitivity of the raw label matrix to the parameters on the short path u* = 0.0072, z1 = 4.524881427043898e-3: the box runs (+-1e-9,
# +-1e-7) and point runs at x + d e_k (d = +-1e-9, +-1e-7, k = 0..3); every point's raw matrix must lie in the balls of the box run
cd ~/w364t/solver/proof
RAW=~/choptuik-large-d-raw/I364-labrev-sprite/sens
mkdir -p $RAW
PY="nice -n 10 $HOME/venv/bin/python j1_labelflow_M3_rev.py"
COMMON="--M=3 --ustar=0.0072 --z1=4.524881427043898e-3"
$PY flow $COMMON --json=$RAW/centre.json > $RAW/centre.log 2>&1
for b in 1e-9 1e-7; do
  f=1e5; [ $b = 1e-7 ] && f=1e7
  $PY flow $COMMON --box=$b --tubefac=$f --json=$RAW/box_$b.json > $RAW/box_$b.log 2>&1
done
X0=(2.726475886 1.015603095 0.144419478488 0.011087425887)
for d in 1e-9 -1e-9 1e-7 -1e-7; do
  for k in 0 1 2 3; do
    X=("${X0[@]}")
    X[$k]=$(python3 -c "from decimal import Decimal as D; print(D('${X0[$k]}')+D('$d'))")
    $PY flow $COMMON --x=${X[0]},${X[1]},${X[2]},${X[3]} --json=$RAW/pt_d${d}_k$k.json > $RAW/pt_d${d}_k$k.log 2>&1
  done
done
for b in 1e-9 1e-7; do
  pts=$(ls $RAW/pt_d*.json | grep -E "pt_d-?${b}_" | tr '\n' ',' | sed 's/,$//')
  $PY sens --M=3 --box=$RAW/box_$b.json --centre=$RAW/centre.json --pts=$pts > $RAW/sens_$b.log 2>&1; echo "sens $b exit $?" >> $RAW/../exit_codes_run.txt
done
