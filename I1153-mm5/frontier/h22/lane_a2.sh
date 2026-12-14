#!/bin/bash
# lane_a2.sh NAME THREADS N : lane_b2.sh for lane A, after t5's 2026-12-14 23:15 order (the same pilot, flags and walk check as lane B2). The pilot is main 6e2e7554's (pjo_c.sh, worktree
# choptuik-1153p) with --chord_from 1e-5 --chord_max 30 added to lane.sh's flags; the walk check is chk_rp_b.py (convergence, |F| < 1e-26,
# and (Delta - Delta0) within 5e-11 of point n-2's). A failure writes lane_stop_A.txt only, so lane B goes on; the global lane_stop.txt
# (or a hold) still stops this lane. DRY=1 prints the command and stops after the first point; LANE_PROBE, LANE_STOP and
# LANE_STOP_A override the log and the two stop files for tests.
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; H=$R/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
PROBE=${LANE_PROBE:-$H/probe_stop.txt}; GSTOP=${LANE_STOP:-$H/lane_stop.txt}; BSTOP=${LANE_STOP_A:-$H/lane_stop_A.txt}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $PROBE; }
stopped() { [ -f "$GSTOP" ] || [ -f "$BSTOP" ]; }
NAME=$1; THR=$2; n=$3
while true; do
  m=$((n-1))
  for k in $((n-2)) $((n-3)) $((n-4)); do
    while true; do
      $T ok $k; rc=$?
      [ $rc -eq 0 ] && break
      if [ $rc -eq 2 ]; then log "lane $NAME: STOP, point $k failed its walk check; W$m not started"; touch $BSTOP; exit 0; fi
      if stopped; then log "lane $NAME: STOP file present, W$m not started"; exit 0; fi
      sleep 30
    done
  done
  if stopped; then log "lane $NAME: STOP file present, W$m not started"; exit 0; fi
  D=$($T dstr $n); TAG=$($T tag $n); D0=$($T d0 $n) || { log "lane $NAME: STOP, Delta0 of W$m failed its cross-check"; touch $BSTOP; exit 0; }
  SRC=$($T npz $((n-2)))
  [ -f "$SRC" ] || { log "lane $NAME: STOP, source state $SRC missing"; touch $BSTOP; exit 0; }
  log "lane $NAME: starting W$m D $D from W$((n-3)) ($SRC), Delta0 $D0 (6 P$((n-2)) - 8 P$((n-3)) + 3 P$((n-4)); Lagrange equal), threads $THR, pilot main 6e2e7554 with --chord_from 1e-5 --chord_max 30"
  CMD="$SRC $H/W$m --D $D --Delta0 $D0 --tag $TAG --threads $THR --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30"
  if [ -n "$DRY" ]; then echo "DRY: NICE=10 bash $S/pjo_c.sh $H/run_W$m.out $CMD"; exit 0; fi
  mkdir -p $H/W$m
  printf '\nW%s Delta0 (written %s UTC, before it starts): %s\nD %s from the converged state of point %s; Delta0 = 6 P%s - 8 P%s + 3 P%s, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Pilot: main 6e2e7554 (worktree choptuik-1153p) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before.\n' \
    "$m" "$(date -u '+%Y-%m-%d %H:%M')" "$D0" "$D" "$((n-2))" "$((n-2))" "$((n-3))" "$((n-4))" >> $H/README.md
  NICE=10 bash $S/pjo_c.sh $H/run_W$m.out $CMD
  WJ=$(ls $H/W$m/${TAG}_D*_M320.json 2>/dev/null | head -n 1)
  if [ -z "$WJ" ]; then ok="no (no json: the run stopped before writing one; see run_W$m.out)"
  else ok=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $n 2>&1); fi
  echo "$ok" > $H/W$m/check.txt
  log "W$m walk check: $ok"
  case "$ok" in yes*) ;; *) log "lane $NAME: STOP, W$m failed its gate or walk check; lane stop for A only, lane B goes on"; touch $BSTOP; exit 0 ;; esac
  n=$((n+2))
done
