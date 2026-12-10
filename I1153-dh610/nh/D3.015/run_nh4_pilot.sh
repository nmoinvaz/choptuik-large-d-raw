#!/bin/bash
# #1153 step 4: the pilot solve of D 3.0150 from the nh states (after the build, K3xP3 gate passed, predictions pushed).
# systemd-run --user --unit=i1153nh4p bash run_nh4_pilot.sh ; hard stop 14:30 UTC
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.015
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
left=$(( $(date -u -d '2026-12-10 14:30' +%s) - $(date -u +%s) ))
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, cap left $left s" >> $O/run.out
timeout $left nice -n 10 $PY -u i1153/pilot.py $O/nh3150s_D3.0150_M320.npz $O --it_max 8 --tag nh3150 --threads 10 \
  --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 > $O/pilot.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC pilot rc $rc" >> $O/run.out
echo $rc > $O/run.rc
