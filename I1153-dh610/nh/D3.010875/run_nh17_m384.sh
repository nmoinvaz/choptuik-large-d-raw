#!/bin/bash
# #1153 D 3.010875 (t5, 11 Dec ~11:10 UTC): one Newton call at M 384 from the state after call 2, resampled exactly (build_seed_rn.py) and on the kernel's own plan for every
# segment (plan_all.py, F539). No gate, no replan. Run only if the Jacobian test (desk_nh15.md) is not positive. systemd-run --user --unit=i1153nh17p bash run_nh17_m384.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC M 384 call start, rev $(git rev-parse --short=8 HEAD), threads 10" >> $O/pilot_m384.out
timeout 14400 nice -n 10 $PY -u i1153/pilot.py $O/nh310875_it2_D3.010875_M384.npz $O --it_max 1 --tag nh310875m384 --threads 10 \
  --min_cut 0 --tol 1e-20 --floor_cut 0 >> $O/pilot_m384.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC M 384 call end rc $rc" >> $O/pilot_m384.out
