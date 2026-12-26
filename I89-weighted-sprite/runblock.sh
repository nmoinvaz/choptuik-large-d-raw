#!/bin/bash
cd ~/whardy/solver/inner_conv
until grep -q "done 100 0.055" ~/outhardy/runmat.log; do sleep 5; done
for D in 100 60; do
  nice -n 10 ~/venv/bin/python far_weighted.py block ~/outhardy/states/u_13_90_$D.npz --r=0.04 --J=90 --M=13 --dm=14 --N=151 --procs=2 --out=$HOME/outhardy/mat/B_D${D}_r04.npz
  echo done block $D $(date -u +%H:%M)
done
