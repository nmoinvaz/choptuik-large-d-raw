#!/bin/bash
# #1153 seed 3.0110r on its full replan (t5's hc 03:10 UTC 13 Dec): one pilot run, 10 threads. systemd-run --user --unit=i1153nhf1 bash run_f3110.sh
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.0110f
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nhf/hp || exit 1
echo "$(date -u '+%F %T') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, hard stop in 21600 s" >> $O/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $R/D3.0110/nh3110r_D3.0110_M320.npz $O --replan --replan_all --tol_step 1e-32 --hmax 0.05 --tag nh3110f \
  --threads 10 --it_max 8 --tol 1e-26 --floor_cut 10 >> $O/pilot.out 2>&1
echo "$(date -u '+%F %T') UTC pilot end rc $?" >> $O/pilot.out
