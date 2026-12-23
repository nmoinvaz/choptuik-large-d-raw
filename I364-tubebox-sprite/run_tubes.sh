#!/bin/bash
# the tube over the box at M = 3 (rp 0.110, k 12): b = 1e-9 (K = 2) and 1e-7 (K = 3), each with lemma S's own rho at 24 points of the box
cd ~/w364u/solver/proof
RAW=~/rawwt364u/I364-tubebox-sprite
PY="nice -n 10 $HOME/venv/bin/python lemma6_tube_box.py"
for spec in "1e-9 2" "1e-8 2" "1e-7 3"; do
  set -- $spec
  ( ulimit -v 4500000; $PY tube --M=3 --box=$1 --K=$2 --npts=24 --json=$RAW/tube_M3_$1.json > $RAW/tube_M3_$1.log 2>&1; echo "tube M=3 box=$1 K=$2 exit $?" >> $RAW/exit_codes.txt )
done
