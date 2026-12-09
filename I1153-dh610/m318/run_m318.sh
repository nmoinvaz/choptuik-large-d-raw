#!/bin/bash
# #1153: one march step to D 3.018 at M 320 (t5's order, 2026-12-09). Run as: systemd-run --user --unit=i1153m318 -p RuntimeMaxSec=10800 bash <this file>
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
M=$LIVE/I1153-dh610/march
O=$LIVE/I1153-dh610/m318
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC m318 start, rev $(git rev-parse --short=8 HEAD)" >> $O/i1153m318.out
nice -n 10 $HOME/Source/venv-1153/bin/python3 -u i1153/march_rn.py $O $M/mqfr_D3.0200_M320.npz $M/mq_D3.0220_M320.npz $M/mq_D3.0240_M320.npz \
  3.018 --tag m318 --threads 6 --k3 1.65e6 --margin_min 2.8e-4 --refs $HOME/Source/choptuik-large-d-raw-push >> $O/i1153m318.out 2>&1
rc=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC m318 rc $rc" >> $O/i1153m318.out
echo $rc > $O/i1153m318.rc
