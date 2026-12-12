#!/bin/bash
# #1153 cont384: Newton from the cubic start of D $1 (10 threads), start gate 1e-2 (run_c2_build.sh made it); at most 6 calls, stop at tol 1e-12,
# 14 h cap. systemd-run --user --unit=i1153c2s1 bash run_c2_step.sh 3.0202
set -u
D=$1
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
t=c${D//./}
mkdir -p $O/D$D/run
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC step $D start, rev $(git rev-parse --short=8 HEAD), threads 10, cap 14 h, it_max 6" >> $O/run.out
timeout 50400 nice -n 10 $PY -u i1153/pilot.py $O/D$D/${t}qs_D${D}_M384.npz $O/D$D/run --it_max 6 --tag nh --threads 10 --start_max 1e-2 \
  --tol 1e-12 --floor_cut 10 >> $O/logs/step_$D.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC step $D end rc $rc" >> $O/run.out
exit $rc
