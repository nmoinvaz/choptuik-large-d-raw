#!/bin/bash
# handover_b.sh OLDPID : lane B's handover to the chord pilot (t5's 2026-12-14 order). Waits for the old lane B shell OLDPID (lane.sh B 10 4)
# to exit; it exits at the hold (lane_stop.txt, placed 21:01 UTC) after W7's walk check. If its last lane-B line is "STOP file present,
# W9 not started" and W7's check says yes, the hold goes to the Trash and lane_b2.sh B 10 10 takes over (W9 from W7); otherwise nothing starts
# and the hold stays. HOLD, PROBE, LANE_B2 and TRASH override the paths for tests.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
PROBE=${LANE_PROBE:-$H/probe_stop.txt}; HOLD=${HOLD:-$H/lane_stop.txt}; LANE_B2=${LANE_B2:-$H/lane_b2.sh}; TRASH=${TRASH:-$HOME/.Trash}
W7CHK=${W7CHK:-$H/W7/check.txt}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $PROBE; }
OLD=$1
while ps -p $OLD > /dev/null; do sleep 10; done
last=$(grep "lane B:" $PROBE | tail -n 1)
case "$last" in *"STOP file present, W9 not started"*) ;; *) log "handover: old lane B ended otherwise (last lane-B line: $last); nothing started, the hold stays"; exit 1 ;; esac
case "$(cat $W7CHK)" in yes*) ;; *) log "handover: W7's check is not yes ($(cat $W7CHK)); nothing started, the hold stays"; exit 1 ;; esac
[ -f "$HOLD" ] || { log "handover: no hold file at $HOLD; nothing started"; exit 1; }
mv "$HOLD" "$TRASH/lane_stop_hold_$(date -u '+%Y%m%d_%H%M%S').txt" || { log "handover: mv of the hold failed; nothing started"; exit 1; }
log "handover: old lane B stopped at the hold, W7 check yes; hold moved to the Trash; starting lane_b2.sh B 10 10 (W9 from W7)"
exec bash $LANE_B2 B 10 10
