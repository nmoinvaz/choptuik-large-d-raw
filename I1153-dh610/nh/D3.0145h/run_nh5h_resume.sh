#!/bin/bash
# #1153 D 3.0145 (t5, 10 Dec 15:36 UTC): resume from the checkpoint (state 3, |F| 1.07e-17) under AGENTS.md's floor rule in place of
# the c rule: a call that cuts |F| by less than 10x ends the run and logs the floor (pilot.py --floor_cut 10; below 1e-20 its own
# at_floor rule, accept 1e-20). No guard loop. Hard stop 20:37 UTC. Then the last-D replan.
# systemd-run --user --unit=i1153nh5hr bash run_nh5h_resume.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.0145h
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
left=$(( $(date -u -d '2026-12-10 20:37' +%s) - $(date -u +%s) ))
echo "$(date -u '+%F %T') UTC resume start, rev $(git rev-parse --short=8 HEAD), threads 10, hard stop in $left s (20:37 UTC)" >> $O/pilot.out
timeout $left nice -n 10 $PY -u i1153/pilot.py $O/nh3145hs_D3.0145_M320.npz $O --it_max 8 --tag nh3145h --threads 10 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 10 >> $O/pilot.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC resume end rc $rc" >> $O/pilot.out
[ -e $O/nh3145h_D3.0145_M320.json ] && grep -q '"converged": true' $O/nh3145h_D3.0145_M320.json || exit $rc
echo "$(date -u '+%F %T') UTC last-D replan start" >> $O/replan.out
timeout 7200 nice -n 10 $PY -u i1153/pilot.py $O/nh3145h_D3.0145_M320.npz $O --replan --tag nh3145hr --threads 10 >> $O/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $O/replan.out
