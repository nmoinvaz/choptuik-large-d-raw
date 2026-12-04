#!/usr/bin/env bash
# #1153 P2 and P3 on dh610, the last solve: replaces the tail of run_p23.sh after i1153p2-d30425-m320 was already running under
# it. Waits for that unit to end, stops as run_p23.sh does when it did not converge, then solves D 3.0425 at M 384 from the
# converged tilted state of D 3.0430 at M 384 (Delta from the series) under a 10 h cap (36000 s) in place of 6 h, because the
# D 3.0430 M 384 solve took 19919 s. Run as: systemd-run --user --unit=i1153p23b bash run_p23b.sh
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
while systemctl --user is-active --quiet i1153p2-d30425-m320.service; do sleep 20; done
if [ "$(cat $RAW/i1153p2-d30425-m320.rc 2>/dev/null)" != 0 ]; then
  echo "i1153p2-d30425-m320 did not converge ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p23_stopped.txt
  exit 1
fi
u=i1153p2-d30425-m384
systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec=36000 bash -lc \
  "cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $RAW/pilot_D3.0430_M384.npz $RAW --D 3.0425 --Delta0 2.426271035955 --threads 10 > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
if [ "$(cat $RAW/$u.rc 2>/dev/null)" != 0 ]; then
  echo "$u did not converge ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p23_stopped.txt
  exit 1
fi
