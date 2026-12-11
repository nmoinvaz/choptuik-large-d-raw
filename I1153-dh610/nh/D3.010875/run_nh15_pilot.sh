#!/bin/bash
# #1153 D 3.010875 (t5, 11 Dec 09:51 UTC): the pilot from the built start, the same stop rules (it_max 8, floor_cut 10, gate 1e-3 after 3 calls, 6 h), then the last-D replan on its own plan.
# Run only after the start |F| passed the gate (1.5e-2).
# systemd-run --user --unit=i1153nh15p bash run_nh15_pilot.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, hard stop in 21600 s" >> $O/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $O/nh310875s_D3.010875_M320.npz $O --it_max 8 --tag nh310875 --threads 10 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $O/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC pilot end rc $rc" >> $O/pilot.out
[ -e $O/nh310875_D3.010875_M320.json ] && grep -q '"converged": true' $O/nh310875_D3.010875_M320.json || exit $rc
echo "$(date -u '+%F %T') UTC last-D replan start" >> $O/replan.out
timeout 7200 nice -n 10 $PY -u i1153/pilot.py $O/nh310875_D3.010875_M320.npz $O --replan --tag nh310875r --threads 10 >> $O/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $O/replan.out
