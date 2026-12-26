#!/bin/bash
cd ~/whardy/solver/inner_conv
for spec in "200 0.04 04" "60 0.04 04" "40 0.04 04" "60 0.055 055" "100 0.055 055"; do
  set -- $spec
  nice -n 10 ~/venv/bin/python far_weighted.py matrix ~/outhardy/states/u_13_90_$1.npz --r=$2 --J=90 --N=151 --L=14 --nq=60 --nm=7 --procs=3 --out=$HOME/outhardy/mat/K_D$1_r$3.npz
  echo done $1 $2 $(date -u +%H:%M)
done
