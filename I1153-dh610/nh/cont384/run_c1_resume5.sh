#!/bin/bash
# #1153 cont384: Newton from the cubic start of D 3.0211 (8 threads), start gate 1e-2.
# systemd-run --user --unit=i1153c1s1 bash run_c1_step1.sh
set -u
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
mkdir -p $O/D3.0211/run
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC step 3.0211 resume (tol check, it_max 5), rev $(git rev-parse --short=8 HEAD), threads 8, cap 1 h" >> $O/run.out
timeout 3600 nice -n 10 $PY -u i1153/pilot.py $O/D3.0211/c30211cqs_D3.0211_M384.npz $O/D3.0211/run --it_max 5 --tag nh --threads 8 --start_max 1e-2 \
  --tol 1e-12 --floor_cut 10 >> $O/logs/step_3.0211.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC step 3.0211 resume end rc $rc" >> $O/run.out
exit $rc
