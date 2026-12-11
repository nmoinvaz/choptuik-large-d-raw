#!/bin/bash
# #1153 D 3.0110 (t5, 11 Dec 06:05 UTC): the pilot from start (a) (the parabola with the hold; the cubic's max|F| 1.073e-2 against 6.759e-3), the
# same stop rules as D 3.01125 (it_max 8, floor_cut 10, 6 h), then the last-D replan on the converged state's own plan.
# systemd-run --user --unit=i1153nh13p bash run_nh13_pilot.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.0110
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, hard stop in 21600 s" >> $O/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $O/nh3110s_D3.0110_M320.npz $O --it_max 8 --tag nh3110 --threads 10 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $O/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC pilot end rc $rc" >> $O/pilot.out
[ -e $O/nh3110_D3.0110_M320.json ] && grep -q '"converged": true' $O/nh3110_D3.0110_M320.json || exit $rc
echo "$(date -u '+%F %T') UTC last-D replan start" >> $O/replan.out
timeout 7200 nice -n 10 $PY -u i1153/pilot.py $O/nh3110_D3.0110_M320.npz $O --replan --tag nh3110r --threads 10 >> $O/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $O/replan.out
