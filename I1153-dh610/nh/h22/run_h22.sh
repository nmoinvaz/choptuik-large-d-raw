#!/bin/bash
# #1153 h22 chain (t5's hc 02:47 UTC 14 Dec 2026): after the first walk's unit ends with all five points passed, stage 1 (null test, M 320),
# stage 2 (D 3.0150 at M 384, 22 nodes), stage 3 (the 22-node walk). Each stage is its own file, so a later stage can change while an earlier one runs.
# A stage that fails ends the chain. systemd-run --user --unit=i1153h22 bash run_h22.sh
set -u
H=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384j
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
until ! systemctl --user is-active -q i1153walkj; do sleep 60; done
grep -q "walk end: all five points passed" $O/run.out || { log "the first walk did not end with all five points passed: no h22 chain"; exit 4; }
for u in i1153junk3 i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16 i1153polish i1153walkj2 i1153floorj2; do
  systemctl --user is-active -q $u && { log "unit $u active: not starting the h22 chain"; exit 3; }
done
for st in run_h22_s1_null.sh run_h22_s2_3150.sh run_h22_s3_walk.sh; do
  bash $H/$st; rc=$?
  [ $rc = 0 ] || { log "chain ends: $st exit $rc"; exit $rc; }
done
log "chain end"
