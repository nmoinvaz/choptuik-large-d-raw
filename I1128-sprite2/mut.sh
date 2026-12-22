#!/bin/sh
cd ~/w1128
rm -f ~/out1128/mut_exit.txt
for m in flux nm1 bound planted; do
  nice -n 10 ~/venv/bin/python -u solver/lit_gaps_dss/slaving_bound.py ~/states/release_ls_h31_D250.0000.npz ~/states/release_ls_h31_D1000.0000.npz --mutate=$m --fast=1 > ~/out1128/mut_$m.log 2>&1
  echo "mutate=$m exit $?" >> ~/out1128/mut_exit.txt
done
