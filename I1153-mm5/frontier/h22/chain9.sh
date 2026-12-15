#!/bin/bash
# chain9.sh : restarts lane B at W23 (n = 24) when chain8.sh (W16_newchart) has ended, t5's order of 2026-12-15 06:4x ("restart lane B at W23 with the copy start").
# Waits for the line "chain8 rc" in chain8.out, checks that lane_stop_B.txt is there and that no global lane_stop.txt is, renames lane_stop_B.txt to lane_stop_B_W16_newchart.txt
# and runs lane_b4.sh B 10 24 (its keep-chart build of W23 fails B1 by design, 3.98e-4 under 4.0e-4, and the lane runs the copy start from W21, as the lane script does).
# Overrides for tests: H, LANEB, C8OUT, PROBE.
H=${H:-$HOME/Source/raw-1274/I1153-mm5/frontier/h22}
LANEB=${LANEB:-$H/lane_b4.sh}; C8OUT=${C8OUT:-$H/chain8.out}; PROBE=${PROBE:-$H/probe_stop.txt}
log() { echo "$(date -u '+%H:%M:%S') $*" | tee -a $PROBE; }
log "chain9: waiting for chain8 (W16_newchart) to end, then lane B restarts at W23"
until grep -q "^chain8 rc" $C8OUT 2>/dev/null; do sleep 20; done
[ -f $H/lane_stop.txt ] && { log "chain9: global lane_stop.txt present; lane B not restarted"; exit 1; }
[ -f $H/lane_stop_B.txt ] || { log "chain9: lane_stop_B.txt missing (someone moved it); lane B not restarted"; exit 1; }
mv $H/lane_stop_B.txt $H/lane_stop_B_W16_newchart.txt || { log "chain9: could not rename lane_stop_B.txt; lane B not restarted"; exit 1; }
log "chain9: $(grep '^chain8 rc' $C8OUT); lane_stop_B.txt renamed to lane_stop_B_W16_newchart.txt; restarting lane B from W23 (lane_b4.sh B 10 24)"
cd $H && bash $LANEB B 10 24 > $H/lane_B5.out 2>&1
echo "lane B5 rc $? $(date -u '+%H:%M:%S')" >> $H/lane_B5.out
