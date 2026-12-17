#!/bin/bash
# renew.sh N : the chart renewal of the h22 walk (#1153). The points N-6 .. N-1 (the anchors: the build of N reads N-2 .. N-5,
# its walk check N-1 .. N-6, the build of N + 1 reads N-1 .. N-4) are put on one new chart and re-solved, so that the lanes go
# on from N with built starts (build_start.sh KEEP=1) on that chart. Steps, each logged with a UTC time in OUT/renew.log (and
# the main ones in probe_stop.txt); any failed bar writes OUT/renew_stop.txt, prints "RENEW no REASON" and exits 1:
#   0. preflight: lane_stop.txt present, no lane script running, the six anchors passed their walk checks and are on one
#      chart (chart_same.py), point N not started, no chart_map.txt yet, march_rn.py of HPR has --at_z1 and --chart_from.
#   1. design: march_rn.py --build --at_z1 at anchor N-1 (its own converged state, its own D): h designed afresh (eps0 5e-4),
#      the valley planned there. Controls first: --mutate sign and zero must exit 1 with a B1: FAIL line. Then the build must
#      exit 0, build_gate.py must pass (B1 >= 0.8 eps0, B2, state 0 max|F| <= 1e-3) and the log must say "(plan predicted
#      state)" (a fresh plan, not Z1's fallback). Its npz is C, the new chart.
#   2. re-chart: anchors N-2 .. N-6, each from its own converged state at its own D with --at_z1 --keep_chart --chart_from C.
#      Controls sign, zero (B1: FAIL) and keep (KEEP: FAIL) first, then the build, build_gate.py --keep.
#   3. solves: pilot.py on each built start with the lanes' flags (no --D, no --Delta0), two at a time, THR threads each.
#      Bar: converged, reason tol or floor, max|F| <= 1e-26.
#   4. plan check: planchk/point_check.sh on the six (own-plan |F| <= 1e-20, stored within 10x of the record), rc 0.
#   5. one chart: chart_same.py on C and the six solved states, rc 0, and its --mutate control rc 1; the old and the new chart
#      at anchor N-1 must differ (rc 1).
#   6. offsets: OUT/chart_map.txt written (K -> the renewed json), offsets.py: O1 |d5| <= 5e-11 and O2 2.2e-9 <= offset <=
#      9.2e-9 at every anchor; its controls --plant 6e-11, --mutate window and --mutate mixed must each exit 1.
#   7. install: lane_tools.py of this folder (it reads chart_map.txt) must answer as the walk's for points 0 .. N-1 with no
#      map (lt_equiv.py, and its --mutate control must fail); the walk's lane_tools.py is copied to OUT/lane_tools_before.py,
#      the new one put in its place, OUT/chart_map.txt copied to the walk's folder, and json K must give the renewed states.
#      Prints "RENEW yes ..." and the two lane commands. START_LANES=1 also renames lane_stop.txt to lane_stop_chart2.txt and
#      starts lane_b6.sh and lane_a6.sh (FIRST_CTL=1) in the background.
# A rerun skips a build whose gate already passes and a solve whose record already passes; a stopped solve resumes from its
# checkpoint (pilot.py's own resume). DRY=1 runs the preflight (failures reported, not fatal), prints every command and
# runs nothing. Overrides for tests: R, H, OUT, TOOLS, PY, BPY, HPR, MARCH, REFS, PJO, PCHK, BTHR, THR, PROBE, LANE_PGREP,
# LANEA, LANEB, SLEEP.
set -u
N=${1:?usage: renew.sh N}
R=${R:-$HOME/Source/raw-1274}; H=${H:-$R/I1153-mm5/frontier/h22}; OUT=${OUT:-$H/chart2}
TOOLS=${TOOLS:-$(cd "$(dirname "$0")" && pwd)}
PY=${PY:-$HOME/Source/venv-1274/bin/python}; BPY=${BPY:-$PY}
HPR=${HPR:-$HOME/Source/choptuik-1153r/hp}; MARCH=${MARCH:-i1153/march_rn.py}; REFS=${REFS:-$R}
PJO=${PJO:-$HOME/Source/i1274-scratch/pjo_d.sh}; PCHK=${PCHK:-$H/planchk/point_check.sh}
BTHR=${BTHR:-4}; THR=${THR:-10}; PROBE=${PROBE:-$H/probe_stop.txt}
LANE_PGREP=${LANE_PGREP:-'lane_[ab][0-9]+\.sh|chk_rp_b\.py|pilot\.py .*frontier/h22/W[0-9]'}
LANEA=${LANEA:-$TOOLS/lane_a6.sh}; LANEB=${LANEB:-$TOOLS/lane_b6.sh}
DRY=${DRY:-}
T="$PY -I $H/lane_tools.py"
FLAGS="--tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30"
mkdir -p "$OUT" || { echo "RENEW no cannot make $OUT"; exit 1; }
LOG=$OUT/renew.log
stamp() { date -u '+%Y-%m-%d %H:%M:%S'; }
log() { echo "$(stamp) $*" | tee -a "$LOG"; }
say() { log "$*"; echo "$(date -u '+%H:%M:%S') renew: $*" >> "$PROBE"; }
final() { echo "$*" | tee -a "$LOG"; }
stop() {
  if [ -n "$DRY" ]; then log "DRY: would STOP: $*"; return 0; fi
  say "STOP: $*"; echo "$(stamp) $*" > "$OUT/renew_stop.txt"; final "RENEW no $*"; exit 1
}
dry() { [ -n "$DRY" ] && { log "DRY: $*"; return 0; }; return 1; }
wd() { echo "W$(($1 - 1))"; }  # the folder of point K

# 0. preflight
if [ -z "$DRY" ]; then
  mkdir "$OUT/renew.lock" 2> /dev/null || { echo "RENEW no another renew.sh holds $OUT/renew.lock (rmdir it if none runs)"; exit 1; }
  trap 'rmdir "$OUT/renew.lock"' EXIT
fi
log "renew.sh N $N: anchors $((N-6))..$((N-1)) ($(wd $((N-6)))..$(wd $((N-1)))), OUT $OUT, march_rn.py of $HPR ($(git -C "$HPR" rev-parse --short=8 HEAD 2>/dev/null || echo '?')), builds $BTHR threads, solves $THR threads two at a time${DRY:+, DRY}"
[ -f "$OUT/renew_stop.txt" ] && stop "a previous renewal stopped ($(cat "$OUT/renew_stop.txt")); move OUT/renew_stop.txt away to rerun"
[ "$N" -ge 10 ] || stop "N $N: the anchors must be W points (N >= 10)"
[ -f "$H/lane_stop.txt" ] || stop "lane_stop.txt is absent: the lanes may start a point on the old chart"
pg=$(pgrep -fl -- "$LANE_PGREP" 2>/dev/null | grep -v pgrep)
[ -z "$pg" ] || stop "a lane, walk check or walk pilot is running: $(echo "$pg" | head -n 2 | tr '\n' ';' | cut -c1-200)"
[ -f "$H/chart_map.txt" ] && stop "chart_map.txt already in $H: a renewal is installed"
ls "$H/$(wd "$N")"/*_M320.json > /dev/null 2>&1 && stop "point $N ($(wd "$N")) already has a record"
for k in $(seq $((N-6)) $((N-1))); do
  $T ok "$k"; rc=$?
  [ $rc -eq 0 ] || stop "anchor $k ($(wd "$k")) has not passed its walk check (lane_tools.py ok $k: $rc)"
  for f in "$($T json "$k")" "$($T npz "$k")"; do [ -f "$f" ] || stop "anchor $k: $f missing"; done
done
grep -q -- '--chart_from' "$HPR/$MARCH" 2>/dev/null && grep -q -- '--at_z1' "$HPR/$MARCH" || stop "$HPR/$MARCH has no --at_z1 and --chart_from"
for f in "$H/build_gate.py" "$H/chk_rp_b.py" "$PCHK" "$PJO" "$TOOLS/chart_same.py" "$TOOLS/offsets.py" "$TOOLS/lt_equiv.py" \
         "$TOOLS/lane_tools.py" "$REFS/I1067-dh610/series_D3.0475_M512_N12.npz" "$REFS/I1153-mac/p3/pilot_predictions.csv"; do
  [ -f "$f" ] || stop "$f missing"
done
OLDS=$(for k in $(seq $((N-6)) $((N-1))); do $T npz "$k"; done | tr '\n' ' ')
cs=$($PY -I "$TOOLS/chart_same.py" --no_segs $OLDS 2>&1) || stop "the anchors are not on one chart before the renewal: $cs"
log "the old chart of the anchors: $cs (h and h'; their plans may differ by lane)"
say "renewal of anchors $((N-6))..$((N-1)) starts${DRY:+ (DRY)}: design at $(wd $((N-1))), then re-chart, solve, check, install"

# 1 and 2. builds
build() {  # K MODE (design | rechart): sets BUILT to the built npz
  local k=$1 mode=$2 m d tag out z1 extra ctl gk mu mark rc g
  m=$((k-1)); d=$($T dstr "$k"); tag=$($T tag "$k")c2b; out=$OUT/$(wd "$k")/build; z1=$($T npz "$k")
  if [ "$mode" = design ]; then extra="--at_z1"; ctl="sign zero"; gk=""
  else extra="--at_z1 --keep_chart --chart_from $C"; ctl="sign zero keep"; gk="--keep"; fi
  if [ -z "$DRY" ] && g=$($PY -I "$H/build_gate.py" "$out" "$tag" $gk 2>&1); then
    if [ "$mode" = design ]; then grep -q '(plan predicted state)' "$out/${tag}_build.out" || stop "point $k design: the plan is not a fresh one (Z1's fallback)"; fi
    BUILT=${g%% *}; log "build of point $k ($mode): already passed, skipped: $g"; return 0
  fi
  mkdir -p "$out"
  for mu in $ctl; do
    mark=' B1: FAIL'; [ "$mu" = keep ] && mark=' KEEP: FAIL'
    dry "cd $HPR && nice -n 10 $BPY -I -u $MARCH --build $out $z1 - - $d --tag ${tag}_$mu --threads $BTHR --mutate $mu $extra --refs $REFS > $out/${tag}_${mu}_build.out" && continue
    ( cd "$HPR" && nice -n 10 "$BPY" -I -u "$MARCH" --build "$out" "$z1" - - "$d" --tag "${tag}_$mu" --threads "$BTHR" --mutate "$mu" $extra \
        --refs "$REFS" ) > "$out/${tag}_${mu}_build.out" 2>&1
    rc=$?
    log "point $k $mode control $mu rc $rc (must be 1 with a$mark line: $(grep -c "$mark" "$out/${tag}_${mu}_build.out") such lines)"
    [ $rc -eq 1 ] && grep -q "$mark" "$out/${tag}_${mu}_build.out" || stop "point $k $mode: control $mu did not fail at${mark% FAIL} (rc $rc)"
  done
  if dry "cd $HPR && nice -n 10 $BPY -I -u $MARCH --build $out $z1 - - $d --tag $tag --threads $BTHR $extra --refs $REFS > $out/${tag}_build.out; $PY -I $H/build_gate.py $out $tag $gk"; then
    BUILT="$out/${tag}s_D<dname>_M320.npz"; return 0
  fi
  ( cd "$HPR" && nice -n 10 "$BPY" -I -u "$MARCH" --build "$out" "$z1" - - "$d" --tag "$tag" --threads "$BTHR" $extra --refs "$REFS" ) \
    > "$out/${tag}_build.out" 2>&1
  rc=$?
  log "point $k $mode build rc $rc: $(grep -h 'model margin\|kernel on the new chart' "$out/${tag}_build.out" | tail -n 2 | cut -c10-200 | tr '\n' ';')"
  [ $rc -eq 0 ] || stop "point $k $mode: the build exited $rc (see $out/${tag}_build.out)"
  g=$($PY -I "$H/build_gate.py" "$out" "$tag" $gk 2>&1) || stop "point $k $mode: build gate: $g"
  if [ "$mode" = design ]; then grep -q '(plan predicted state)' "$out/${tag}_build.out" || stop "point $k design: the plan is not a fresh one (Z1's fallback)"; fi
  BUILT=${g%% *}; log "point $k $mode gate: $g"
}
BUILT=""; build $((N-1)) design; C=$BUILT; START_N1=$BUILT
log "the new chart C: $C"
START=(); START[$((N-1))]=$START_N1
for k in $(seq $((N-2)) -1 $((N-6))); do build "$k" rechart; START[$k]=$BUILT; done
say "builds passed: design at $(wd $((N-1))), re-charted $(wd $((N-2)))..$(wd $((N-6)))"

# 3. solves, two at a time
conv() {  # JSON: exit 0 when converged, reason tol or floor, max|F| <= 1e-26
  $PY -I - "$1" <<'PYEOF'
import json, sys
j = json.load(open(sys.argv[1]))
ok = j.get("converged") is True and j.get("reason") in ("tol", "floor") and j.get("F", 1) <= 1e-26
print("pass" if ok else "FAIL", "converged", j.get("converged"), "reason", j.get("reason"), "F", j.get("F"), "calls", j.get("newton_calls"),
      "chords", j.get("chord_rows"), "wall_s", j.get("wall_s"), "own_plan_steps", j.get("own_plan_steps"), "steps", j.get("steps_tilted"), "Delta", j.get("Delta_str"))
sys.exit(0 if ok else 1)
PYEOF
}
rec() { ls "$OUT/$(wd "$1")/$($T tag "$1")c2"_D*_M320.json 2>/dev/null | head -n 1; }
solve() {  # K
  local k=$1 tag o
  tag=$($T tag "$k")c2; o=$OUT/$(wd "$k")
  dry "NICE=10 bash $PJO $OUT/run_$(wd "$k").out ${START[$k]} $o --tag $tag --threads $THR $FLAGS" && return 0
  j=$(rec "$k"); [ -n "$j" ] && conv "$j" > /dev/null && { log "solve of point $k: already converged, skipped"; return 0; }
  log "solve of point $k ($(wd "$k")) starts: $(basename "${START[$k]}") -> $o, tag $tag, $THR threads"
  NICE=10 bash "$PJO" "$OUT/run_$(wd "$k").out" "${START[$k]}" "$o" --tag "$tag" --threads "$THR" $FLAGS
  log "solve of point $k ended rc $?"
}
for pair in "$((N-1)) $((N-2))" "$((N-3)) $((N-4))" "$((N-5)) $((N-6))"; do
  set -- $pair
  solve "$1" & p1=$!; solve "$2" & p2=$!; wait $p1; wait $p2
  [ -n "$DRY" ] && continue
  for k in "$1" "$2"; do
    j=$(rec "$k"); [ -n "$j" ] || stop "point $k: no record (see $OUT/run_$(wd "$k").out)"
    v=$(conv "$j") || stop "point $k: $v"
    say "point $k ($(wd "$k")) on the new chart: $v"
  done
done

# 4. plan check
mkdir -p "$OUT/planchk"
WS=$(for k in $(seq $((N-6)) $((N-1))); do wd "$k"; done | tr '\n' ' ')
if ! dry "PC_H=$OUT PC_Q=$OUT/planchk PC_STOP=$OUT/planchk_stop.txt bash $PCHK $WS"; then
  PC_H=$OUT PC_Q=$OUT/planchk PC_STOP=$OUT/planchk_stop.txt bash "$PCHK" $WS > "$OUT/planchk/point_check.out" 2>&1
  rc=$?; log "point_check.sh rc $rc: $(grep -h 'own-plan' "$OUT/planchk/point_check.out" | tr '\n' ';' | cut -c1-400)"
  [ $rc -eq 0 ] || stop "point_check.sh rc $rc (see $OUT/planchk/point_check.out)"
fi

# 5. one chart
NEWS=$(for k in $(seq $((N-6)) $((N-1))); do j=$(rec "$k"); echo "${j%.json}.npz"; done | tr '\n' ' ')
if ! dry "$PY -I $TOOLS/chart_same.py $C <the six solved npz>; the same with --mutate (rc 1); chart_same.py old and new at point $((N-1)) (rc 1)"; then
  cs=$($PY -I "$TOOLS/chart_same.py" "$C" $NEWS 2>&1) || stop "the renewed states are not on one chart: $cs"
  ct=$($PY -I "$TOOLS/chart_same.py" --mutate "$C" $NEWS 2>&1) && stop "chart_same.py --mutate passed: $ct"
  co=$($PY -I "$TOOLS/chart_same.py" --no_segs "$($T npz $((N-1)))" "$C" 2>&1) && stop "the new chart is the old one: $co"
  say "one chart: $cs; control: $ct; old against new: $co"
fi

# 6. offsets
if ! dry "write $OUT/chart_map.txt; $PY -I $TOOLS/offsets.py $H $OUT/chart_map.txt $N, then with --plant 6e-11, --mutate window, --mutate mixed (each rc 1)"; then
  { echo "# chart 2 of the h22 walk (renew.sh $N, $(stamp) UTC): point K, the state re-solved on it (relative to h22)"
    for k in $(seq $((N-6)) $((N-1))); do j=$(rec "$k"); echo "$k ${j#$H/}"; done; } > "$OUT/chart_map.txt"
  $PY -I "$TOOLS/offsets.py" "$H" "$OUT/chart_map.txt" "$N" > "$OUT/offsets.txt" 2>&1 || stop "offsets: $(tail -n 2 "$OUT/offsets.txt" | tr '\n' ';')"
  for c in "--plant 6e-11" "--mutate window" "--mutate mixed"; do
    o=$($PY -I "$TOOLS/offsets.py" "$H" "$OUT/chart_map.txt" "$N" $c 2>&1) && stop "offsets control $c passed: $(echo "$o" | tail -n 1)"
    echo "control $c: $(echo "$o" | tail -n 1)" >> "$OUT/offsets.txt"
  done
  say "offsets: $(grep '^d5' "$OUT/offsets.txt" | cut -c1-220); $(grep '^offsets' "$OUT/offsets.txt" | head -n 1)"
fi

# 7. install
if ! dry "cp $TOOLS/lane_tools.py $H/lane_tools_c2.py; $PY -I $TOOLS/lt_equiv.py $H/lane_tools.py $H/lane_tools_c2.py $N (and --mutate, rc 1); cp $H/lane_tools.py $OUT/lane_tools_before.py; mv $H/lane_tools_c2.py $H/lane_tools.py; cp $OUT/chart_map.txt $H/chart_map.txt"; then
  cp "$TOOLS/lane_tools.py" "$H/lane_tools_c2.py" || stop "cannot copy lane_tools.py"
  e=$($PY -I "$TOOLS/lt_equiv.py" "$H/lane_tools.py" "$H/lane_tools_c2.py" "$N" 2>&1) \
    || { mv "$H/lane_tools_c2.py" "$OUT/lane_tools_refused.py"; stop "lane_tools.py of $TOOLS differs from the walk's: $e"; }
  ec=$($PY -I "$TOOLS/lt_equiv.py" "$H/lane_tools.py" "$H/lane_tools_c2.py" "$N" --mutate 2>&1) \
    && { mv "$H/lane_tools_c2.py" "$OUT/lane_tools_refused.py"; stop "lt_equiv.py --mutate passed: $ec"; }
  cp "$H/lane_tools.py" "$OUT/lane_tools_before.py" && mv -f "$H/lane_tools_c2.py" "$H/lane_tools.py" || stop "cannot install lane_tools.py"
  cp "$OUT/chart_map.txt" "$H/chart_map.txt" || stop "cannot install chart_map.txt"
  for k in $(seq $((N-6)) $((N-1))); do
    [ "$($T json "$k")" = "$(rec "$k")" ] || stop "after the install lane_tools.py json $k is $($T json "$k"), not $(rec "$k")"
  done
  d0=$($T d0 "$N") || stop "lane_tools.py d0 $N failed after the install"
  say "installed: lane_tools.py ($e; control: $ec), chart_map.txt; d0 of point $N on the new chart $d0"
fi
if [ $((N % 2)) -eq 0 ]; then LN=B; LS=$LANEB; LO=A; LOS=$LANEA; else LN=A; LS=$LANEA; LO=B; LOS=$LANEB; fi
CMDS="lane $LN: cd $H && FIRST_CTL=1 nohup bash $LS $LN $THR $N > $H/lane_${LN}_c2.out 2>&1 &; lane $LO: cd $H && FIRST_CTL=1 nohup bash $LOS $LO $THR $((N+1)) > $H/lane_${LO}_c2.out 2>&1 &"
if [ -n "$DRY" ]; then log "DRY: $CMDS"; final "RENEW dry: every step printed, nothing run"; exit 0; fi
final "RENEW yes chart $(echo "$cs" | cut -d' ' -f2), anchors $((N-6))..$((N-1)) re-solved; $(grep '^offsets' "$OUT/offsets.txt" | head -n 1); lanes: $CMDS"
if [ -n "${START_LANES:-}" ]; then
  for f in "$LS" "$LOS"; do [ -f "$f" ] || stop "$f missing; lanes not started"; done
  mv "$H/lane_stop.txt" "$H/lane_stop_chart2.txt" || stop "cannot rename lane_stop.txt; lanes not started"
  ( cd "$H" && FIRST_CTL=1 nohup bash "$LS" "$LN" "$THR" "$N" > "$H/lane_${LN}_c2.out" 2>&1 & )
  ( cd "$H" && FIRST_CTL=1 nohup bash "$LOS" "$LO" "$THR" $((N+1)) > "$H/lane_${LO}_c2.out" 2>&1 & )
  say "lane_stop.txt renamed to lane_stop_chart2.txt; lane $LN started at point $N, lane $LO at $((N+1)) (FIRST_CTL=1)"
fi
exit 0
