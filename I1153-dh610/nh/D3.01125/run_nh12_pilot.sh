#!/bin/bash
# #1153 D 3.01125 (t5, 10 Dec 19:38 and 21:20 UTC): the pilot from the built start, no c rule: the floor rule (pilot.py --floor_cut 10 with --floor_dz 1e-12, b81c5abaa: a call that cuts |F|
# by under 10x ends the run and logs the floor only if its max|dz| <= 1e-12; below 1e-20 its own at_floor rule), hard stop 6 h after the start, then the last-D replan
# on the state's own plan. Run only after the start |F| passed the gate (1.5e-2).
# systemd-run --user --unit=i1153nh12p bash run_nh12_pilot.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.01125
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, hard stop in 21600 s" >> $O/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $O/nh31125s_D3.011250_M320.npz $O --it_max 8 --tag nh31125 --threads 10 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $O/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC pilot end rc $rc" >> $O/pilot.out
[ -e $O/nh31125_D3.011250_M320.json ] && grep -q '"converged": true' $O/nh31125_D3.011250_M320.json || exit $rc
echo "$(date -u '+%F %T') UTC last-D replan start" >> $O/replan.out
timeout 7200 nice -n 10 $PY -u i1153/pilot.py $O/nh31125_D3.011250_M320.npz $O --replan --tag nh31125r --threads 10 >> $O/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $O/replan.out
