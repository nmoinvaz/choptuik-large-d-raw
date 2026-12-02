#!/bin/bash
# #1107 amendment 2: the e > 0 marches at M 16, jP 9 and jP 11, from hp's D 30.0688 state; 2 Jacobian workers each
{
cd /home/nathan/Source/choptuik-1107 || exit 1
O=/home/nathan/Source/raw-i1107/I1107-dh610/step2
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
git log --oneline -1
for J in 9 11; do
  $PY hp/i1107/negn_march.py pos $O/march16j$J --state hp/data/modecount_state_D30.0688_M48.npz --M 16 --kc 220 \
    --ks 160 --xm 0.46875 --jP $J --e_stop 0.008 --tol 1e-24 --procs 2 --ds 0.025 --ds_max 1.0 --steps 150 \
    > $O/march16j${J}_pos.log 2>&1 &
done
wait
exit
}
