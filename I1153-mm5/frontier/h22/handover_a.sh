#!/bin/bash
# handover_a.sh OLDLANE PILOT : lane A's handover to the chord pilot (t5's 2026-12-14 23:15 order). The old lane (pid OLDLANE, `bash lane.sh A 8 5`)
# reads only the global lane_stop.txt, which lane B2 reads too, so it is killed at the start of this script instead (SIGSTOP does not hold: its
# zsh parent continues it); its W8 pilot, pid PILOT, runs on. When the
# W8 run has ended ("job rc" in its log and PILOT gone) this script does what lane.sh would: chk_rp.py on W8, W8/check.txt, the log line; it also
# runs chk_rp_b.py (the bar of W9: convergence, |F| < 1e-26, within 5e-11 of point n-2) and needs both to say yes. Then
# lane_a2.sh A 10 11 (W10 from W8) takes over; on a no, W8/check.txt says no and nothing starts.
# Overrides for tests: LANE_PROBE, RUNLOG, N (point of W8, default 9), CHK, LANE_A2, D0_OVERRIDE, KILLCMD_MATCH.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; S=$HOME/Source/i1274-scratch
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
PROBE=${LANE_PROBE:-$H/probe_stop.txt}; LANE_A2=${LANE_A2:-$H/lane_a2.sh}
N=${N:-9}; M=$((N-1)); RUNLOG=${RUNLOG:-$H/run_W$M.out}; CHK=${CHK:-$H/W$M/check.txt}; MATCH=${KILLCMD_MATCH:-"bash lane.sh A 8 5"}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $PROBE; }
OLD=$1; PIL=$2
cmd=$(ps -p $OLD -o command= 2>&1)
[ "$cmd" = "$MATCH" ] || { log "handover A: pid $OLD is '$cmd', not '$MATCH'; nothing signaled, nothing started"; exit 1; }
alive() { [ "$(ps -p $1 -o stat= 2>/dev/null | cut -c1)" != "" ] && [ "$(ps -p $1 -o stat= | cut -c1)" != "Z" ]; }
alive $PIL || { log "handover A: W$M pilot pid $PIL is not running; nothing signaled, nothing started"; exit 1; }
kill -9 $OLD || { log "handover A: kill -9 $OLD failed; nothing started"; exit 1; }
sleep 1
log "handover A: old lane A (pid $OLD) killed (now '$(ps -p $OLD -o command= 2>&1)'); W$M pilot (pid $PIL, '$(ps -p $PIL -o stat= | tr -d ' ')') runs on; waiting for its end, then the W$M check and lane_a2.sh A 10 $((N+2))"
while alive $PIL || ! grep -q "^job rc" $RUNLOG; do sleep 10; done
TAG=$($T tag $N); WJ=$($T json $N); D0=${D0_OVERRIDE:-$($T d0 $N)}
if [ ! -f "$WJ" ]; then ok="no (no json: the run stopped before writing one; see $RUNLOG)"; okb="no"
else
  ok=$($PY -I $S/chk_rp.py "$WJ" "$D0" "${WJ%.json}.npz" 2>&1)
  okb=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $N 2>&1)
fi
case "$ok" in yes*) case "$okb" in yes*) res=yes ;; *) res=no ;; esac ;; *) res=no ;; esac
if [ $res = yes ]; then echo "$ok" > $CHK; else echo "no: chk_rp: $ok | chk_rp_b: $okb" > $CHK; fi
log "W$M walk check: $(cat $CHK)"
log "W$M walk check (bar 5e-11, chk_rp_b.py): $okb"
[ $res = yes ] || { log "handover A: W$M failed its check; lane A2 not started (lane B2 reads the same check)"; exit 1; }
log "handover A: W$M check yes; starting lane_a2.sh A 10 $((N+2)) (W$((M+2)) from W$M, chord pilot, 10 threads)"
exec bash $LANE_A2 A 10 $((N+2))
