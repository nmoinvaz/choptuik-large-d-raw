#!/bin/bash
# #1153 seed 3.0110r on a full replan: the plan-only checks of the merged pilot.py (t5's hc 03:10 UTC 13 Dec). systemd-run --user --unit=i1153nhf0 bash run_check.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.0110f
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nhf/hp || exit 1
mkdir -p $O/check/all $O/check/ctl
S=$R/D3.0110/nh3110r_D3.0110_M320.npz
echo "$(date -u '+%F %T') UTC check all start, rev $(git rev-parse --short=8 HEAD)" >> $O/check/run.out
nice -n 10 $PY -u i1153/pilot.py $S $O/check/all --replan --replan_all --it_max 0 --tol_step 1e-32 --hmax 0.05 --tag nh3110fa --threads 4 --tol 1e-26 --floor_cut 10 > $O/check/all.out 2>&1
echo "$(date -u '+%F %T') UTC check all end rc $?" >> $O/check/run.out
nice -n 10 $PY -u i1153/pilot.py $S $O/check/ctl --replan --it_max 0 --tol_step 1e-32 --hmax 0.05 --tag nh3110fc --threads 4 --tol 1e-26 --floor_cut 10 > $O/check/ctl.out 2>&1
echo "$(date -u '+%F %T') UTC check ctl end rc $?" >> $O/check/run.out
