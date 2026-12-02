#!/bin/bash
# #1107 amendment 2: the e > 0 march at M 20, jP 11, from hp's D 30.0688 state, on the Mac (2 Jacobian workers, nice 10)
{
cd /Users/nathan/Source/choptuik-1107 || exit 1
O=/Users/nathan/Source/choptuik-large-d-raw-i1107/I1107-mac/step2
git log --oneline -1
nice -n 10 /Users/nathan/venv-314/bin/python hp/i1107/negn_march.py pos $O/march20j11 \
  --state hp/data/modecount_state_D30.0688_M48.npz --M 20 --kc 220 --ks 220 --xm 0.4375 --jP 11 --e_stop 0.008 \
  --tol 1e-24 --procs 2 --ds 0.025 --ds_max 1.0 --steps 150 > $O/march20j11_pos.log 2>&1
exit
}
