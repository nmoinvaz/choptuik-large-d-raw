#!/bin/bash
# lane.sh NAME THREADS N : one lane of t5's two-lane walk (12:59 order). Point n starts from point n-2 (copy start) with
# Delta0 = 6 P(n-2) - 8 P(n-3) + 3 P(n-4), W2's pilot flags and gates; then n += 2. A failed gate or walk check writes lane_stop.txt
# (no new start in either lane). DRY=1 prints the command and stops after the first point; LANE_PROBE sets the log file.
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; H=$R/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python; T="$PY -I $H/lane_tools.py"
PROBE=${LANE_PROBE:-$H/probe_stop.txt}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $PROBE; }
NAME=$1; THR=$2; n=$3
while true; do
  m=$((n-1))
  for k in $((n-2)) $((n-3)) $((n-4)); do
    while true; do
      $T ok $k; rc=$?
      [ $rc -eq 0 ] && break
      if [ $rc -eq 2 ]; then log "lane $NAME: STOP, point $k failed its walk check; W$m not started"; touch $H/lane_stop.txt; exit 0; fi
      if [ -f $H/lane_stop.txt ]; then log "lane $NAME: STOP file present, W$m not started"; exit 0; fi
      sleep 30
    done
  done
  if [ -f $H/lane_stop.txt ]; then log "lane $NAME: STOP file present, W$m not started"; exit 0; fi
  D=$($T dstr $n); TAG=$($T tag $n); D0=$($T d0 $n) || { log "lane $NAME: STOP, Delta0 of W$m failed its cross-check"; touch $H/lane_stop.txt; exit 0; }
  SRC=$($T npz $((n-2)))
  [ -f "$SRC" ] || { log "lane $NAME: STOP, source state $SRC missing"; touch $H/lane_stop.txt; exit 0; }
  log "lane $NAME: starting W$m D $D from W$((n-3)) ($SRC), Delta0 $D0 (6 P$((n-2)) - 8 P$((n-3)) + 3 P$((n-4)); Lagrange equal), threads $THR"
  CMD="$SRC $H/W$m --D $D --Delta0 $D0 --tag $TAG --threads $THR --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8"
  if [ -n "$DRY" ]; then echo "DRY: NICE=10 bash $S/pjo.sh $H/run_W$m.out $CMD"; exit 0; fi
  mkdir -p $H/W$m
  printf '\nW%s Delta0 (written %s UTC, before it starts): %s\nD %s from the converged state of point %s; Delta0 = 6 P%s - 8 P%s + 3 P%s, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0).\n' \
    "$m" "$(date -u '+%Y-%m-%d %H:%M')" "$D0" "$D" "$((n-2))" "$((n-2))" "$((n-3))" "$((n-4))" >> $H/README.md
  NICE=10 bash $S/pjo.sh $H/run_W$m.out $CMD
  WJ=$(ls $H/W$m/${TAG}_D*_M320.json 2>/dev/null | head -n 1)
  if [ -z "$WJ" ]; then ok="no (no json: the run stopped before writing one; see run_W$m.out)"
  else ok=$($PY -I $S/chk_rp.py "$WJ" "$D0" "${WJ%.json}.npz" 2>&1); fi
  echo "$ok" > $H/W$m/check.txt
  log "W$m walk check: $ok"
  case "$ok" in yes*) ;; *) log "lane $NAME: STOP, W$m failed its gate or walk check; no new two-step start"; touch $H/lane_stop.txt; exit 0 ;; esac
  n=$((n+2))
done
