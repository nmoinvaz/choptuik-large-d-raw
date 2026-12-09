#!/bin/bash
# #1153: one march step to D 3.019 at M 320 (t5's order, 2026-12-09). Run as: systemd-run --user --unit=i1153m319 -p RuntimeMaxSec=10800 bash <this file>
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
M=$LIVE/I1153-dh610/march
O=$LIVE/I1153-dh610/m319
PY=$HOME/Source/venv-1153/bin/python3
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC m319 start, rev $(git rev-parse --short=8 HEAD)" >> $O/i1153m319.out
for mu in sign zero; do
  nice -n 10 $PY -u i1153/march_rn.py --build $O $M/mqfr_D3.0200_M320.npz $M/mq_D3.0220_M320.npz $M/mq_D3.0240_M320.npz 3.019 \
    --tag m319s_$mu --threads 6 --mutate $mu --refs $HOME/Source/choptuik-large-d-raw-push > $O/m319s_${mu}_build.out 2>&1
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC control $mu rc $? (must be 1)" >> $O/i1153m319.out
done
nice -n 10 $PY -u i1153/march_rn.py $O $M/mqfr_D3.0200_M320.npz $M/mq_D3.0220_M320.npz $M/mq_D3.0240_M320.npz \
  3.019 --tag m319 --threads 6 --k3 1.7e6 --margin_min 2.8e-4 --refs $HOME/Source/choptuik-large-d-raw-push >> $O/i1153m319.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC m319 rc $rc" >> $O/i1153m319.out
echo $rc > $O/i1153m319.rc
