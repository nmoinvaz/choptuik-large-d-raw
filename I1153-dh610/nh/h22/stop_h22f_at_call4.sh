#!/bin/bash
# #1153 h22 (t5's hc 14 Dec 2026, after call 2 of D 3.01475): stops the half step's unit i1153h22f once its call 4 starts, i.e. after call 3's
# checkpoint is saved, so the floor A/B restarts from it. Does nothing if the unit has ended by itself.
# systemd-run --user --unit=i1153h22stop bash stop_h22f_at_call4.sh
H=${H7:-$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22}
U=${UNIT:-i1153h22f}
L=${LOGF:-$H/D3.01475/cj301475h22_D3.014750_M384.log}
PAT=${PAT:-'Newton call 4 of'}
echo "$(date -u '+%F %T') UTC stopper: waits for '$PAT' in $(basename $L) or the end of unit $U" >> $H/run.out
until grep -q "$PAT" $L || ! systemctl --user is-active -q $U; do sleep 5; done
if systemctl --user is-active -q $U; then
  systemctl --user stop $U
  echo "$(date -u '+%F %T') UTC stopper: unit $U stopped at '$PAT' (rc $?)" >> $H/run.out
else
  echo "$(date -u '+%F %T') UTC stopper: unit $U ended by itself" >> $H/run.out
fi
