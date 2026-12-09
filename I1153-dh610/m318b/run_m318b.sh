#!/bin/bash
# #1153: D 3.018 at M 320 from 3.019, 3.020, 3.022 (t5's order, 2026-12-09). Run as: systemd-run --user --unit=i1153m318b -p RuntimeMaxSec=14400 bash <this file>
# The wait for the 3.019 jac_diag is not part of the 3 h cap.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610
O=$R/m318b
PY=$HOME/Source/venv-1153/bin/python3
Z="$R/m319/m319r_D3.0190_M320.npz $R/march/mqfr_D3.0200_M320.npz $R/march/mq_D3.0220_M320.npz"
until [ -e $R/m319/diag/i1153diag319.rc ]; do sleep 20; done
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC m318b start, rev $(git rev-parse --short=8 HEAD)" >> $O/i1153m318b.out
for mu in sign zero; do
  nice -n 10 $PY -u i1153/march_rn.py --build $O $Z 3.018 --tag m318bs_$mu --threads 6 --mutate $mu --refs $LIVE-push > $O/m318bs_${mu}_build.out 2>&1
  rc=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC control $mu rc $rc (must be 1)" >> $O/i1153m318b.out
done
timeout 10800 nice -n 10 $PY -u i1153/march_rn.py $O $Z 3.018 --tag m318b --threads 6 --k3 1.7e6 --margin_min 2.8e-4 --refs $LIVE-push >> $O/i1153m318b.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC m318b rc $rc" >> $O/i1153m318b.out
echo $rc > $O/i1153m318b.rc
