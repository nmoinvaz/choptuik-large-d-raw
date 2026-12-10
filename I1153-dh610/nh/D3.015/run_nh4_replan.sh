#!/bin/bash
# #1153: the march's own last-D replan (march_rn.py, tag + "r", pilot defaults) of the converged D 3.0150 state, whose own plan
# (1601 tilted steps) is longer than the 1589 used. systemd-run --user --unit=i1153nh4rp bash run_nh4_replan.sh ; hard stop 14:30 UTC
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.015
PY=$HOME/Source/venv-1153/bin/python3
left=$(( $(date -u -d '2026-12-10 14:30' +%s) - $(date -u +%s) ))
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC replan start, cap left $left s" >> $O/replan.out
timeout $left nice -n 10 $PY -u i1153/pilot.py $O/nh3150_D3.0150_M320.npz $O --replan --tag nh3150r --threads 10 >> $O/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $O/replan.out
