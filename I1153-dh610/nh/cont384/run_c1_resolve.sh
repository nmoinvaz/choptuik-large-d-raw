#!/bin/bash
# #1153 cont384: re-solve D 3.022 M 384 on the nh chart (state from node_half.py), feeder tolerance 1e-12, 8 threads.
# systemd-run --user --unit=i1153c1r bash run_c1_resolve.sh
set -u
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC resolve 3.022 start, rev $(git rev-parse --short=8 HEAD), threads 8" >> $O/run.out
timeout 14400 nice -n 10 $PY -u i1153/pilot.py $O/states/nhs_D3.0220_M384.npz $O/states --it_max 4 --tag nh --threads 8 --start_max 0.4 \
  --tol 1e-12 --floor_cut 10 >> $O/logs/resolve_3.0220.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC resolve 3.022 end rc $rc" >> $O/run.out
exit $rc
