#!/bin/bash
# the two controls of newton_matched.py: each must exit 1 with a FAIL line and no traceback
cd ~/Source/choptuik-large-d-raw/I1203-mm5/followon
ST=~/Source/choptuik-large-d-raw/I1203-mm5/pilot/states/tmap_tmap_lowDhm_x0.000157-0.975_D3.0500_M384_L0.4_M160_s1.9635_L0.4_M128_s1.9635.npz
P=~/venv-i1157/bin/python
for m in skip tamper; do
  ( nice -n 10 $P -u newton_matched.py $ST ctl_newton/$m --threads=2 --hmax=0.05 --mutate=$m > ctl_newton_$m.log 2>&1; echo "rc $?" >> ctl_newton_$m.log ) &
done
wait
echo "job rc done $(date -u '+%H:%M:%S')"
