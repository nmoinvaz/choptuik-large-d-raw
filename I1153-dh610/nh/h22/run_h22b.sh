#!/bin/bash
# #1153 h22 chain 2 (t5's hc 05:07 UTC 14 Dec 2026): stage 2 (the file in STAGE2: run_h22_s2_3150.sh after a 21-node pass, run_h22_s2r_restart22.sh
# after a restart), then stage 3's first point (D 3.0145), then stage 1 (the M 320 null test), then the rest of stage 3. Each stage is its own
# file; a stage that fails ends the chain. Replaces run_h22.sh, whose unit is stopped. STAGE2=... systemd-run --user --unit=i1153h22b bash run_h22b.sh
set -u
H=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384j
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
STAGE2=${STAGE2:?STAGE2 names the stage 2 file}
[ -f $H/$STAGE2 ] || { log "chain 2: no $STAGE2"; exit 2; }
until ! systemctl --user is-active -q i1153walkj; do sleep 60; done
if [ "$STAGE2" = run_h22_s2_3150.sh ]; then
  grep -q "walk end: all five points passed" $O/run.out || { log "the first walk did not end with all five points passed: no h22 chain"; exit 4; }
fi
for u in i1153junk3 i1153ab320v1274 i1153ab320v1153 i1153nh16t10 i1153nh16 i1153polish i1153walkj2 i1153floorj2 i1153h22; do
  systemctl --user is-active -q $u && { log "unit $u active: not starting chain 2"; exit 3; }
done
log "chain 2 start: stage 2 $STAGE2, then stage 3 D 3.0145, stage 1, stage 3 rest"
for st in "$STAGE2" "PTS=3.0145 run_h22_s3_walk.sh" run_h22_s1_null.sh run_h22_s3_walk.sh; do
  case "$st" in PTS=*) env ${st%% *} bash $H/${st##* };; *) bash $H/$st;; esac; rc=$?
  [ $rc = 0 ] || { log "chain 2 ends: $st exit $rc"; exit $rc; }
done
log "chain 2 end"
