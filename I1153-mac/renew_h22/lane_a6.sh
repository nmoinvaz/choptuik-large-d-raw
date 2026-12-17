#!/bin/bash
# lane_a6.sh NAME THREADS N : lane_a5.sh with two changes for a chart renewal (renew.sh and chart_map.txt, #1153).
# Before each build, chart_same.py --no_segs must find its four states Z1..Z4 on one chart (M, nodes, series orders,
# h and h' bit for bit; the plans may differ by lane), else the lane stops: build_start.sh's KEEP compares Z1 only, and a
# cubic that mixed two charts would carry 4 to 20 times their offset into its start. FIRST_CTL=1 runs two controls after
# the first point's walk check passes, and each must print no or the lane stops: chk_rp_b.py with --plant J, J = 6e-11
# with d6's sign (so |d6 + J| > 5e-11 whatever d6 is), and chk_rp_b.py with LANE_MAP a copy of chart_map.txt without
# point n-6 (its old-chart record read instead). CS overrides chart_same.py's path (default: beside this script), and
# LANE_H, LANE_PY and LANE_S the walk's folder, the interpreter and the scratch folder, for tests.
# Every other step is lane_a5.sh's; the rest of this header is its.
# lane_a5.sh NAME THREADS N : lane_a4.sh with one change (t5's m404, 2026-12-16, after every segment's plan was
# replanned at the walk states by pilot.py --replan --replan_all): FIRST_SRC=<state.npz> replaces the first point's source
# state and skips its build, so the first point runs from that state with --D and --Delta0 as a copy start does. Every
# later point is lane_a4.sh's. The rest of this header is lane_a4.sh's.
# lane_a4.sh NAME THREADS N : lane_b4.sh for lane A (t5's 2026-12-15 03:10 order: lane A builds every start from now on). The only differences: the stop file
# is lane_stop_A.txt, and the first point may be built from points n-1..n-4 (LAG1=1, t5's order for W14 from W13, W12, W11, W10); every later point is built from n-2..n-5 as in lane B4.
# The rest of this header is lane_b4.sh's. lane_b3.sh with the build keeping Z1's chart (t5's 2026-12-15 order after W13's walk check failed on the redesigned chart;
# march_rn.py --build --keep_chart of main d069412f, worktree choptuik-1153q). Per point: build_start.sh with KEEP=1 (sign and zero controls, each exits 1 with
# a B1: FAIL line, and the keep control, exit 1 with a KEEP: FAIL line; the build from points n-2, n-3, n-4, n-5 with --delta0 quad --hold_k 0 --z4; B1, B2 and
# KEEP pass; state 0 max|F| not above 1e-3). On a pass the pilot starts from the built npz with lane_b2's flags and no --D or --Delta0 (the build already carries D and
# its cubic Delta; --Delta0 would replace it by the parabola's and make state 0 differ from the gated one). On any failure of those steps the point runs from
# the copy start exactly as lane_b2.sh does, and the log says so. The walk check is chk_rp_b.py against the parabola Delta0 of lane_tools.py d0 either way.
# A failure of the pilot or of the walk check writes lane_stop_A.txt only, so lane B goes on; the global lane_stop.txt still stops this lane.
# DRY=1 stops after the build step and prints the pilot command; BTHR sets the build's threads (default 4). LANE_PROBE, LANE_STOP, LANE_STOP_B, BDIR, PJO
# and (for build_start.sh) MARCH, BPY, REFS, FMAX override paths for tests. LANE_STOP_A replaces LANE_STOP_B for the lane's own stop file.
S=${LANE_S:-$HOME/Source/i1274-scratch}; R=$HOME/Source/raw-1274; H=${LANE_H:-$R/I1153-mm5/frontier/h22}
PY=${LANE_PY:-$HOME/Source/venv-1274/bin/python}; T="$PY -I $H/lane_tools.py"
PROBE=${LANE_PROBE:-$H/probe_stop.txt}; GSTOP=${LANE_STOP:-$H/lane_stop.txt}; BSTOP=${LANE_STOP_A:-$H/lane_stop_A.txt}
PJO=${PJO:-$S/pjo_d.sh}
HPQ=${HPQ:-$HOME/Source/choptuik-1153q/hp}
BTHR=${BTHR:-4}
CS=${CS:-$(cd "$(dirname "$0")" && pwd)/chart_same.py}
log() { echo "$(date -u '+%H:%M:%S') $*" >> $PROBE; }
stopped() { [ -f "$GSTOP" ] || [ -f "$BSTOP" ]; }
NAME=$1; THR=$2; n=$3; LAG=${LAG1:-2}
while true; do
  m=$((n-1))
  for k in $((n-LAG)) $((n-LAG-1)) $((n-LAG-2)) $((n-LAG-3)); do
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
  SRC=$($T npz $((n-LAG))); Z2=$($T npz $((n-LAG-1))); Z3=$($T npz $((n-LAG-2))); Z4=$($T npz $((n-LAG-3)))
  FIRST=""; if [ -n "$FIRST_SRC" ]; then SRC=$FIRST_SRC; FIRST_SRC=""; FIRST=1; fi
  for f in "$SRC" "$Z2" "$Z3" "$Z4"; do
    [ -f "$f" ] || { log "lane $NAME: STOP, source state $f missing"; touch $BSTOP; exit 0; }
  done
  mkdir -p $H/W$m
  BD=${BDIR:-$H/W$m/build}
  log "lane $NAME: W$m D $D: building the start from points $((n-LAG)), $((n-LAG-1)), $((n-LAG-2)), $((n-LAG-3)) (build_start.sh KEEP=1, --keep_chart, $BTHR threads, controls first); copy start would be $SRC"
  if [ -n "$FIRST" ]; then
    bline="BUILD no (lane_a5.sh: the first point starts from FIRST_SRC, no build)"
    log "lane $NAME: W$m starts from FIRST_SRC $SRC (t5 m404), no build"
  else
    cs=$($PY -I $CS --no_segs $SRC $Z2 $Z3 $Z4 2>&1)
    if [ $? -ne 0 ]; then log "lane $NAME: STOP, the four build states of W$m are not on one chart ($cs)"; touch $BSTOP; exit 0; fi
    log "lane $NAME: W$m build states on one chart: $cs"
    bline=$(KEEP=1 HP=$HPQ bash $H/build_start.sh $BD ${TAG}b $D $SRC $Z2 $Z3 $Z4 ${BTHR:-4} | tail -n 1)
  fi
  case "$bline" in
    "BUILD yes "*)
      START=${bline#BUILD yes }; START=${START%% *}; EXTRA=""; how="built start $START"
      log "lane $NAME: W$m build passed: ${bline#BUILD yes }" ;;
    *)
      START=$SRC; EXTRA="--D $D --Delta0 $D0"; how="copy start $SRC"
      log "lane $NAME: W$m build did not pass ($bline): W$m runs from the copy start" ;;
  esac
  log "lane $NAME: starting W$m D $D from the $how, walk-check Delta0 $D0 (6 P$((n-2)) - 8 P$((n-3)) + 3 P$((n-4)); Lagrange equal), threads $THR, pilot main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30"
  CMD="$START $H/W$m $EXTRA --tag $TAG --threads $THR --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30"
  if [ -n "$DRY" ]; then echo "DRY: NICE=10 bash $PJO $H/run_W$m.out $CMD"; exit 0; fi
  printf '\nW%s Delta0 (written %s UTC, before it starts): %s\nD %s, the walk check'"'"'s parabola 6 P%s - 8 P%s + 3 P%s, Decimal at 60 digits, equal to the Lagrange parabola (lane_tools.py d0). Start: %s. Pilot: main d069412f (worktree choptuik-1153q) with --chord_from 1e-5 --chord_max 30; kernel and driver of venv-1274 as before. The build keeps the chart and plan of Z1 (--keep_chart).%s\n' \
    "$m" "$(date -u '+%Y-%m-%d %H:%M')" "$D0" "$D" "$((n-2))" "$((n-3))" "$((n-4))" "$how" \
    "$([ -f ${LANE_MAP:-$H/chart_map.txt} ] && echo ' Chart 2: the renewed points of chart_map.txt (renew.sh).')" >> $H/README.md
  NICE=10 bash $PJO $H/run_W$m.out $CMD
  WJ=$(ls $H/W$m/${TAG}_D*_M320.json 2>/dev/null | head -n 1)
  if [ -z "$WJ" ]; then ok="no (no json: the run stopped before writing one; see run_W$m.out)"
  else ok=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $n 2>&1); fi
  echo "$ok" > $H/W$m/check.txt
  log "W$m walk check: $ok"
  case "$ok" in yes*) ;; *) log "lane $NAME: STOP, W$m failed its gate or walk check; lane stop for A only, lane B goes on"; touch $BSTOP; exit 0 ;; esac
  if [ -n "$FIRST_CTL" ]; then
    J=6e-11; case "$(echo "$ok" | sed -n 's/.* d6 \([^ ]*\) .*/\1/p')" in -*) J=-6e-11 ;; esac  # away from zero: |d6 + J| > 5e-11
    c1=$($PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $n --plant $J 2>&1)
    MAPX=$H/W$m/map_without_$((n-6)).txt; grep -v "^$((n-6)) " ${LANE_MAP:-$H/chart_map.txt} > $MAPX
    c2=$(LANE_MAP=$MAPX $PY -I $H/chk_rp_b.py "$WJ" "$D0" "${WJ%.json}.npz" $n 2>&1)
    printf 'plant %s: %s\npoint %s from the old chart: %s\n' "$J" "$c1" "$((n-6))" "$c2" > $H/W$m/check_controls.txt
    log "W$m walk-check controls (each must say no): plant $J: $c1; point $((n-6)) from the old chart: $c2"
    case "$c1" in no*) ;; *) log "lane $NAME: STOP, W$m's walk check passed with $J planted"; touch $BSTOP; exit 0 ;; esac
    case "$c2" in no*) ;; *) log "lane $NAME: STOP, W$m's walk check passed with point $((n-6)) from the old chart"; touch $BSTOP; exit 0 ;; esac
    FIRST_CTL=""
  fi
  LAG=2; n=$((n+2))
done
