#!/bin/bash
# blocks-only residual of the four variant starts (desk_h.py make), 5 threads each, in parallel. No Newton call.
cd ~/Source/choptuik-1153-nh/hp
O=~/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.0145/desk_h
for v in H0 H1 H2 H3; do
  nice -n 10 ~/Source/venv-1153/bin/python3 -u i1153/jac_diag.py $O/$v.npz $O --blocks_only --tag dh_$v --threads 5 > $O/dh_$v.out 2>&1 &
done
wait
