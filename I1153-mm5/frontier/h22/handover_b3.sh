#!/bin/bash
# handover_b3.sh OLDLANE PILOT : lane B's handover to lane_b3.sh (t5's 2026-12-15 order: built starts from W13). The old lane (pid OLDLANE,
# `bash .../lane_b2.sh B 10 10`) is killed at the start of this script (it would start W13 from the copy at the W11 end; as with lane A, a SIGSTOP does not
# hold under the zsh parent); its W11 pilot, pid PILOT, runs on. When the W11 run has ended ("job rc" in its log and PILOT gone) this script does what
# lane_b2.sh would: chk_rp_b.py on W11 (convergence, |F| < 1e-26, within 5e-11 of point n-2's), W11/check.txt, the log line. On yes it execs
# lane_b3.sh B 10 14; on a no it writes lane_stop_B.txt (lane B only) and exits 1.
# Overrides for tests: LANE_PROBE, RUNLOG, N (point of W11, default 12), CHK, LANE_B3, D0_OVERRIDE, KILLCMD_MATCH, LANE_STOP_B.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
PROBE=${LANE_PROBE:-$H/probe_stop.txt}; LANE_B3=${LANE_B3:-$H/lane_b3.sh}; BSTOP=${LANE_STOP_B:-$H/lane_stop_B.txt}
N=${N:-12}; M=$((N-1)); RUNLOG=${RUNLOG:-$H/run_W$M.out}; CHK=${CHK:-$H/W$M/check.txt}; MATCH=${KILLCMD_MATCH:-"bash $H/lane_b2.sh B 10 10"}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $PROBE; }
OLD=$1; PIL=$2
cmd=$(ps -p $OLD -o command= 2>&1)
[ "$cmd" = "$MATCH" ] || { log "handover B: pid $OLD is '$cmd', not '$MATCH'; nothing signaled, nothing started"; exit 1; }
alive() { [ "$(ps -p $1 -o stat= 2>/dev/null | cut -c1)" != "" ] && [ "$(ps -p $1 -o stat= | cut -c1)" != "Z" ]; }
alive $PIL || { log "handover B: W$M pilot pid $PIL is not running; nothing signaled, nothing started"; exit 1; }
kill -9 $OLD || { log "handover B: kill -9 $OLD failed; nothing started"; exit 1; }
sleep 1
log "handover B: old lane B (pid $OLD) killed (now '$(ps -p $OLD -o command= 2>&1)'); W$M pilot (pid $PIL, '$(ps -p $PIL -o stat= | tr -d ' ')') runs on; waiting for its end, then the W$M check and lane_b3.sh B 10 $((N+2))"
while alive $PIL || ! grep -q "^job rc" $RUNLOG; do sleep 10; done
TAG=$($T tag $N); WJ=$($T json $N); D0=${D0_OVERRIDE:-$($T d0 $N)}
if [ ! -f "$WJ" ]; then ok="no (no json: the run stopped before writing one; see $RUNLOG)"
else ok=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $N 2>&1); fi
echo "$ok" > $CHK
log "W$M walk check: $ok"
case "$ok" in yes*) ;; *) log "handover B: W$M failed its check; lane B3 not started, lane_stop_B.txt written (lane A goes on)"; touch $BSTOP; exit 1 ;; esac
log "handover B: W$M check yes; starting lane_b3.sh B 10 $((N+2)) (W$((M+2)) built from W$M, W$((M-1)), W$((M-2)), W$((M-3)); copy start on any build failure)"
exec bash $LANE_B3 B 10 $((N+2))
