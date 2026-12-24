#!/bin/zsh
cd ~/out361nf/runs
S=/home/sprite/w361nf/solver/inner_conv/nk_finite_second.py
P=~/venv/bin/python
for m in none inverse omega; do
  if [ $m = none ]; then X=""; else X="--mutate=$m"; fi
  ( ulimit -v 8500000; nice -n 10 $P $S estimate lad_M25_J40.npy 25 40 52 29 0.05 40 15 --integrity $X ) > est_ctrl_$m.log 2>&1; echo "exit $?" >> est_ctrl_$m.log
done
