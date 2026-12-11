#!/bin/bash
# #1153 D 3.010875 (t5, 11 Dec ~11:05 UTC): one Newton call from the state after call 2 with the centre series' order kc 100 -> 164, no gate, no replan.
# Run only if the Jacobian test (desk_nh15.md) is negative. systemd-run --user --unit=i1153nh16p bash run_nh16_kc.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC kc 164 call start, rev $(git rev-parse --short=8 HEAD), threads 10" >> $O/pilot_kc164.out
timeout 7200 nice -n 10 $PY -u i1153/pilot.py $O/nh310875_it2kc164_D3.010875_M320.npz $O --it_max 1 --tag nh310875k164 --threads 10 \
  --min_cut 0 --tol 1e-20 --floor_cut 0 >> $O/pilot_kc164.out 2>&1
echo "$(date -u '+%F %T') UTC kc 164 call end rc $?" >> $O/pilot_kc164.out
