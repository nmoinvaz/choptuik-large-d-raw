#!/bin/bash
# #1153 h22 chain 3 (t5's hc 06:15 UTC 14 Dec 2026): after the 21-node D 3.0150 point passes (unit i1153v16 ends with "point 3.0150 restart PASS"):
# stage 2 (run_h22_s2c.sh), stage 3's first point (D 3.0145), stage 1 (the M 320 null test), the rest of stage 3 (run_h22_s3c_walk.sh). Each stage is its
# own file; a stage that fails ends the chain. systemd-run --user --unit=i1153h22c bash run_h22c.sh
set -u
H=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384j
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
until ! systemctl --user is-active -q i1153v16; do sleep 60; done
grep -q "point 3.0150 restart PASS" $O/run.out || { log "chain 3: the 21-node 3.0150 restart did not pass: no h22 chain"; exit 4; }
for u in i1153junk3 i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16 i1153polish i1153walkj i1153walkj2 i1153floorj2 i1153h22 i1153h22b i1153w16; do
  systemctl --user is-active -q $u && { log "unit $u active: not starting chain 3"; exit 3; }
done
echo 24 > $H/window_next.txt
log "chain 3 start: stage 2, stage 3 D 3.0145, stage 1, stage 3 rest; window 24 edge 8"
for st in run_h22_s2c.sh "PTS=3.0145 run_h22_s3c_walk.sh" run_h22_s1_null.sh run_h22_s3c_walk.sh; do
  case "$st" in PTS=*) env ${st%% *} bash $H/${st##* };; *) bash $H/$st;; esac; rc=$?
  [ $rc = 0 ] || { log "chain 3 ends: $st exit $rc"; exit $rc; }
done
log "chain 3 end"
