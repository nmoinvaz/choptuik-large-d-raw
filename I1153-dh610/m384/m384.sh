#!/bin/bash
# m384.sh : the M 384 test of the h22 walk on dh610 (#1153): the walk's M error at its bottom stored point, and whether the
# chart offset at W19 is truncation error. Cases (m384_summary.py plan), run in this order, in series:
#   B384  the bottom stored point (BOTTOM, default W56, D 3.00915625) on its kept chart at M 384: Delta(384) - Delta(320)
#   K384  W19 (D 3.0103125) on the kept chart at M 384          N384  W19 on the fresh chart (W19_newchart) at M 384
#   Z384  K384's start with Delta0 the fresh chart's M 320 Delta (null: |Delta(Z384) - Delta(K384)| <= 2e-10)
#   K256, N256  W19 on both charts at M 256, only when the verdict is BETWEEN (M256=auto) or M256=1
# Per case:
#   1. start: hp/i1153/resample_tilted.py from the M 320 state with PY_RS (exact resample of the state and of h, h'; plan and
#      Delta kept); first its controls --method numpy and --mutate parity, each must exit 1 with R3 failed.
#   2. solve: hp/i1153/pilot.py with PY on the start, the walk's flags (FLAGS) and EXTRA, THR threads, nice 10, under a cap
#      of CAP_H hours (timeout; a rerun resumes from the checkpoint). pilot.py ends at tol, at its floor below 1e-20, at
#      the floor rule of AGENTS.md (floor_cut: a call cutting max|F| by under 10x with max|dz| <= 1e-12), at its step cap
#      (it_max) or stall rule where max|dz| stays above 1e-12, or fails (stop_lam, gate, an error). m384_summary.py b1 then
#      judges the record (bar B1: max|F| <= 1e-10, last |dDelta| <= 1e-9 for B384 and 5e-11 for the others).
#   3. point check: pc384.sh (rii.py --check_only, stored and own plan, own-plan |F| <= 10x the final |F|). An own-plan
#      failure with REPLAN_ON_B2=1 runs one pilot.py --replan (the valley segment replanned at the solved state) into
#      CASE/replan/, and the point check again there.
#   4. spectrum (report only, never stops the run): SPEC (solver/lowD_spectrum.py --fit=21:63) on the M 320 source and the
#      solved state into CASE/spectrum.jsonl; the summary line carries |F_1| and beta/sqrt(D - 3) of both and their changes.
#   5. m384_summary.py case: bars B0-B3, one line in summary.txt; then the controls on every case so far, and after K384
#      and N384 (and Z384, M 256) the verdict. A failed bar or control stops the run.
# Before the first solve: api_check.py (PY, with OVERLAY, offers everything the worktree's pilot.py and rii.py call, with
# EXTRA's flags), and a smoke call: pilot.py --it_max 0 on B384's start (imports, chart, residual: about a minute). Either
# failing stops the run before any Newton call. Every step is logged with a UTC time in OUT/m384.log. A stop writes
# OUT/m384_stop.txt, prints "M384 no REASON" and exits 1; the end prints "M384 yes VERDICT ..." and exits 0. A rerun skips
# every start, solve and check that already passed (move m384_stop.txt away first). DRY=1 runs the preflight and prints
# every command, running nothing.
# Env: RAW (the raw clone; default ~/Source/raw-m384), H (the walk's folder), OUT (the task folder, I1153-dh610/m384), HPW
# (the hp folder of the worktree), PY (the python of the solves and checks), OVERLAY (a folder put first on PYTHONPATH for
# PY: an hpkernel driver over PY's kernel; default none), PY_RS (the python of the resample, with resample_z's exact path;
# default PY), KIT (this folder), SPEC (the spectrum reader, default the worktree's solver/lowD_spectrum.py), THR (10),
# CAP_H (16), CAP_H_LO (5, M 256), BOTTOM (W56; none skips B384), NULL (1),
# M256 (auto | 1 | 0), REPLAN_ON_B2 (1), EXTRA (more pilot flags; default "--junk 24 --junk_edge 8 --junk_sigma_floor
# 1e-12", the setting of the lowest |F| of the earlier 22-node M 384 runs; EXTRA= for none), API (1; 0 skips the check),
# API_HP (the hp folder scanned, default HPW), API_ARGS (more api_check.py arguments), API_IGNORE (gaps shown unreachable),
# SMOKE (1), MEM_MIN_GB (8), TIMEOUT (timeout), M384_B1_STRICT (1: B1 takes tol, floor and floor_cut only), and for the
# stub test M384_MHI, M384_MLO, M384_PIN (m384_summary.py's).
set -u
KIT=${KIT:-$(cd "$(dirname "$0")" && pwd)}
RAW=${RAW:-$HOME/Source/raw-m384}; H=${H:-$RAW/I1153-mm5/frontier/h22}; OUT=${OUT:-$RAW/I1153-dh610/m384}
HPW=${HPW:-$HOME/Source/choptuik-m384/hp}; PY=${PY:-$HOME/Source/venv-m384/bin/python}; PY_RS=${PY_RS:-$PY}; OVERLAY=${OVERLAY:-}
THR=${THR:-10}; CAP_H=${CAP_H:-16}; CAP_H_LO=${CAP_H_LO:-5}; BOTTOM=${BOTTOM:-W56}; NULL=${NULL:-1}; M256=${M256:-auto}
REPLAN_ON_B2=${REPLAN_ON_B2:-1}; EXTRA=${EXTRA-"--junk 24 --junk_edge 8 --junk_sigma_floor 1e-12"}; MEM_MIN_GB=${MEM_MIN_GB:-8}
TIMEOUT=${TIMEOUT:-timeout}; DRY=${DRY:-}; SPEC=${SPEC:-$HPW/../solver/lowD_spectrum.py}; API=${API:-1}; API_HP=${API_HP:-$HPW}; API_ARGS=${API_ARGS:-}; SMOKE=${SMOKE:-1}
# rii.py --check_only returns (rii.py line 294) before its mode_lu, mode_jvp and mode_lu_solve calls (lines 298-325)
API_IGNORE=${API_IGNORE-"Solver.mode_jvp,Solver.mode_lu,Solver.mode_lu_solve"}
case " $EXTRA " in *" --junk "*) ;; *) API_IGNORE="$API_IGNORE,driver.junk_subspace(sigma_floor=)" ;; esac  # junk_call only
FLAGS="--tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8"
# pilot.py refuses chord steps with --junk (pilot.py line 869), so they ride only on plain solves
case " $EXTRA " in *" --junk "*) ;; *) FLAGS="$FLAGS --chord_from 1e-5 --chord_max 30" ;; esac
SUM="$PY_RS -I $KIT/m384_summary.py"
export OPENBLAS_NUM_THREADS=1
mkdir -p "$OUT" || { echo "M384 no cannot make $OUT"; exit 1; }
LOG=$OUT/m384.log
stamp() { date -u '+%Y-%m-%d %H:%M:%S'; }
log() { echo "$(stamp) $*" | tee -a "$LOG"; }
stop() {
  if [ -n "$DRY" ]; then log "DRY: would STOP: $*"; return 0; fi
  log "STOP: $*"; echo "$(stamp) $*" > "$OUT/m384_stop.txt"; echo "M384 no $*" | tee -a "$LOG"; exit 1
}
dry() { [ -n "$DRY" ] && { log "DRY: $*"; return 0; }; return 1; }

# 0. preflight
if [ -z "$DRY" ]; then
  mkdir "$OUT/m384.lock" 2> /dev/null || { echo "M384 no another m384.sh holds $OUT/m384.lock (rmdir it if none runs)"; exit 1; }
  trap 'rmdir "$OUT/m384.lock"' EXIT
fi
log "m384.sh: OUT $OUT, H $H, HPW $HPW ($(git -C "$HPW" rev-parse --short=9 HEAD 2> /dev/null || echo '?')), PY $PY, OVERLAY '${OVERLAY}', PY_RS $PY_RS, THR $THR, CAP_H $CAP_H, BOTTOM $BOTTOM, NULL $NULL, M256 $M256, REPLAN_ON_B2 $REPLAN_ON_B2, EXTRA '${EXTRA}'${DRY:+, DRY}"
[ -f "$OUT/m384_stop.txt" ] && stop "a previous run stopped ($(cat "$OUT/m384_stop.txt")); move m384_stop.txt away to rerun"
root=$(git -C "$OUT" rev-parse --show-toplevel 2> /dev/null)
[ -n "$root" ] && [ -f "$root/RAW_DATA_REPO" ] && [ "$(cd "$OUT" && pwd -P)" != "$(cd "$root" && pwd -P)" ] || stop "$OUT is not a task folder of a raw-data clone"
for f in "$HPW/i1153/pilot.py" "$HPW/i1153/resample_tilted.py" "$HPW/i1274/rii.py" "$HPW/resample_check.py" "$HPW/raw_out.py" \
         "$H/planchk/check_stored.py" "$H/planchk/own_gate.py" "$KIT/pc384.sh" "$KIT/m384_summary.py" "$KIT/api_check.py"; do
  [ -f "$f" ] || stop "$f missing"
done
grep -q -- '--chord_from' "$HPW/i1153/pilot.py" || stop "$HPW/i1153/pilot.py has no --chord_from"
[ -f "$SPEC" ] || log "spectrum reader $SPEC missing: the summary lines will say spectrum not read (report only)"
k=$("$PY_RS" -I -c "
import inspect, hpkernel.driver as d
assert 'method' in inspect.signature(d.resample_z).parameters and hasattr(d, '_resample_sums') and hasattr(d, '_RS_MUT'), 'no exact resample_z'
print(d.__file__)" 2>&1) || stop "PY_RS $PY_RS: $(echo "$k" | tail -n 1)"
log "PY_RS driver: $k"
[ -n "$OVERLAY" ] && export PYTHONPATH=$OVERLAY  # for PY's pilot.py and rii.py runs; the -I runs ignore it
ks=$(cd "$HPW" && "$PY" -c "import hpkernel, hpkernel.driver as d; print(hpkernel.__file__, d.__file__)" 2>&1) || stop "PY $PY: $(echo "$ks" | tail -n 1)"
log "PY hpkernel and driver: $ks"
if [ "$API" = 1 ]; then
  ap=$(cd "$HPW" && "$PY" "$KIT/api_check.py" "$API_HP" --extra="$EXTRA" --ignore="$API_IGNORE" $API_ARGS 2>&1); rc=$?
  echo "$ap" > "$OUT/api_check.txt"
  log "api_check: $(echo "$ap" | grep -v '^offered' | tr '\n' ';' | cut -c1-400)"
  [ $rc -eq 0 ] || stop "api: $(echo "$ap" | tail -n 1)"
fi
[ -n "$DRY" ] || { echo "PY $PY, OVERLAY ${OVERLAY:-none}: $ks"; echo "PY_RS $PY_RS: driver $k"
                   echo "hp worktree $HPW HEAD $(git -C "$HPW" rev-parse HEAD 2> /dev/null)"; echo "EXTRA $EXTRA"; } > "$OUT/kernel.txt"
pl=$($SUM plan "$H" --bottom="$BOTTOM" 2>&1) || stop "inputs: $(echo "$pl" | grep -v ' pinned$' | tr '\n' ';' | cut -c1-300)"
log "cases: $(echo "$pl" | tr '\n' ';')"
if command -v free > /dev/null; then
  av=$(free -g | awk '/^Mem:/ {print $7}')
  [ "${av:-0}" -ge "$MEM_MIN_GB" ] || stop "free -g available ${av:-?} GB, below MEM_MIN_GB $MEM_MIN_GB"
  log "memory available ${av} GB"
fi
pg=$(pgrep -fl -- "pilot.py .*$(basename "$(dirname "$OUT")")/$(basename "$OUT")/" 2> /dev/null | grep -v pgrep)
[ -z "$pg" ] || stop "a pilot.py of this folder is running: $(echo "$pg" | head -n 1 | cut -c1-200)"

field() { echo "$pl" | awk -v c="$1" -v n="$2" '$1 == c {print $n}'; }

start() {  # CASE: sets SNPZ
  local c=$1 rel M tag d0 sd mu rc fj a
  rel=$(field "$c" 2); M=$(field "$c" 3); tag=$(field "$c" 4); d0=$(field "$c" 5)
  sd=$OUT/$c/start; SNPZ=$sd/${tag}s_M$M.npz
  if [ -z "$DRY" ] && [ -f "${SNPZ%.npz}.json" ] && [ -f "$SNPZ" ] && \
     [ "$($PY_RS -I -c "import json,sys; print(json.load(open(sys.argv[1]))['ok'])" "${SNPZ%.npz}.json")" = True ]; then
    log "$c start: already passed, skipped ($SNPZ)"; return 0
  fi
  mkdir -p "$sd"
  for mu in numpy parity; do
    if [ $mu = numpy ]; then a="--method numpy"; else a="--mutate parity"; fi
    dry "cd $HPW && nice -n 10 $PY_RS -I i1153/resample_tilted.py $H/$rel $sd/ctl_$mu.npz --M $M $a --truth 0,1 > $sd/ctl_$mu.out (must exit 1, R3: FAIL)" && continue
    ( cd "$HPW" && nice -n 10 "$PY_RS" -I i1153/resample_tilted.py "$H/$rel" "$sd/ctl_$mu.npz" --M "$M" $a --truth 0,1 ) > "$sd/ctl_$mu.out" 2>&1
    rc=$?
    fj=$sd/ctl_${mu}_fail.json
    log "$c start control $mu: rc $rc, $(grep -c '^R3: FAIL' "$sd/ctl_$mu.out") R3: FAIL lines"
    [ $rc -eq 1 ] && grep -q '^R3: FAIL' "$sd/ctl_$mu.out" && [ -f "$fj" ] && [ ! -f "$sd/ctl_$mu.npz" ] || stop "$c start: control $mu did not fail at R3 (rc $rc)"
  done
  a=""; [ "$d0" != "-" ] && a="--delta0 $d0"
  dry "cd $HPW && nice -n 10 $PY_RS -I i1153/resample_tilted.py $H/$rel $SNPZ --M $M $a > $sd/start.out" && return 0
  ( cd "$HPW" && nice -n 10 "$PY_RS" -I i1153/resample_tilted.py "$H/$rel" "$SNPZ" --M "$M" $a ) > "$sd/start.out" 2>&1
  rc=$?
  log "$c start: rc $rc: $(grep -h '^R[1-4]: \|^RESAMPLE' "$sd/start.out" | cut -c1-90 | tr '\n' ';')"
  [ $rc -eq 0 ] && [ -f "$SNPZ" ] || stop "$c start: resample_tilted.py exited $rc (see $sd/start.out)"
}

rec_of() {  # DIR TAG M : the pilot record
  ls "$1/$2"_D*_M"$3".json 2> /dev/null | head -n 1
}
smoke() {  # START: pilot.py --it_max 0 with PY, once
  local d=$OUT/smoke j rc
  if [ -z "$DRY" ] && [ -f "$d/smoke.ok" ]; then log "smoke: already passed, skipped"; return 0; fi
  dry "cd $HPW && nice -n 10 $TIMEOUT 1h $PY -u i1153/pilot.py $1 $d --tag smoke --threads $THR $FLAGS $EXTRA --it_max 0 --no_resume >> $d/run.out" && return 0
  mkdir -p "$d"
  ( cd "$HPW" && nice -n 10 $TIMEOUT 1h "$PY" -u i1153/pilot.py "$1" "$d" --tag smoke --threads "$THR" $FLAGS $EXTRA --it_max 0 --no_resume ) >> "$d/run.out" 2>&1
  rc=$?
  j=$(ls "$d"/smoke_D*.json 2> /dev/null | head -n 1)
  [ -n "$j" ] && ! grep -q Traceback "$d/run.out" || stop "smoke: pilot.py --it_max 0 rc $rc, no record (see $d/run.out: $(tail -n 1 "$d/run.out" | cut -c1-160))"
  v=$($PY_RS -I -c "
import json, math, sys
j = json.load(open(sys.argv[1]))
print('ok' if math.isfinite(j.get('F_start', float('nan'))) else 'BAD', 'start |F| %.3e' % j.get('F_start', float('nan')), 'wall %s s' % j.get('wall_s'))" "$j")
  log "smoke: $v"
  case "$v" in ok*) touch "$d/smoke.ok" ;; *) stop "smoke: $v" ;; esac
}
pilot() {  # START DIR TAG M CAP_HOURS CASE [EXTRA ARGS...]
  local st=$1 d=$2 tag=$3 M=$4 cap=$5 c=$6 rc j v; shift 6
  j=$(rec_of "$d" "$tag" "$M")
  if [ -z "$DRY" ] && [ -n "$j" ] && $SUM b1 "$j" "$c" > /dev/null; then log "solve $tag: already passed B1, skipped ($j)"; return 0; fi
  dry "cd $HPW && nice -n 10 $TIMEOUT ${cap}h $PY -u i1153/pilot.py $st $d --tag $tag --threads $THR $FLAGS $EXTRA $* >> $d/run.out" && return 0
  mkdir -p "$d"
  log "solve $tag starts: $(basename "$st") -> $d, $THR threads, cap ${cap} h"
  ( cd "$HPW" && nice -n 10 $TIMEOUT "${cap}h" "$PY" -u i1153/pilot.py "$st" "$d" --tag "$tag" --threads "$THR" $FLAGS $EXTRA "$@" ) >> "$d/run.out" 2>&1
  rc=$?
  [ $rc -eq 124 ] && stop "solve $tag: the cap of $cap h was reached (the checkpoint is kept; a rerun resumes from it)"
  j=$(rec_of "$d" "$tag" "$M")
  [ -n "$j" ] || stop "solve $tag: no record (pilot rc $rc, see $d/run.out)"
  v=$($SUM b1 "$j" "$c" 2>&1) || stop "solve $tag: B1 $v"
  log "solve $tag: B1 $v"
}
check() {  # NPZ JSON QDIR: sets PCRC
  if [ -z "$DRY" ] && [ -f "$3/pc.rc" ] && [ "$(cat "$3/pc.rc")" = 0 ]; then log "point check $(basename "$1"): already passed, skipped"; PCRC=0; return 0; fi
  dry "PC_PY=$PY PC_PYI=$PY_RS PC_HP=$HPW PC_TOOLS=$H/planchk PC_THREADS=$THR bash $KIT/pc384.sh $1 $2 $3" && { PCRC=0; return 0; }
  PC_PY=$PY PC_PYI=$PY_RS PC_HP=$HPW PC_TOOLS=$H/planchk PC_THREADS=$THR bash "$KIT/pc384.sh" "$1" "$2" "$3" > "$3.out" 2>&1
  PCRC=$?; echo $PCRC > "$3/pc.rc" 2> /dev/null
  log "point check $(basename "$1"): rc $PCRC: $(grep -h 'own-plan\|stored |F|' "$3.out" | tr '\n' ';' | cut -c1-240)"
}
spectrum() {  # CASE NPZ: report only, returns 0 whatever happens
  local c=$1 npz=$2 d=$OUT/$1 rel rc
  rel=$(field "$c" 2)
  dry "cd $HPW/.. && nice -n 10 $TIMEOUT 600 $PY_RS -I $SPEC $H/$rel $npz --fit=21:63 --json=$d/spectrum.jsonl > $d/spectrum.out (report only)" && return 0
  [ -f "$SPEC" ] || { log "$c spectrum: $SPEC missing, not read"; return 0; }
  : > "$d/spectrum.jsonl"
  ( cd "$HPW/.." && nice -n 10 $TIMEOUT 600 "$PY_RS" -I "$SPEC" "$H/$rel" "$npz" --fit=21:63 --json="$d/spectrum.jsonl" ) > "$d/spectrum.out" 2>&1
  rc=$?
  log "$c spectrum (report only): rc $rc: $(cut -c1-110 "$d/spectrum.out" | tr '\n' ';')"
  return 0
}
run_case() {  # CASE
  local c=$1 M tag cap d j line rc
  M=$(field "$c" 3); tag=$(field "$c" 4); d=$OUT/$c; cap=$CAP_H; case $c in *256) cap=$CAP_H_LO ;; esac
  log "case $c ($(field "$c" 2), M $M, tag $tag) begins"
  start "$c"
  [ "$SMOKE" = 1 ] && smoke "$SNPZ"
  pilot "$SNPZ" "$d" "$tag" "$M" "$cap" "$c"
  if [ -n "$DRY" ]; then j="$d/${tag}_D<d>_M$M.json"; else j=$(rec_of "$d" "$tag" "$M"); fi
  check "${j%.json}.npz" "$j" "$d/planchk"
  if [ "$PCRC" -eq 3 ] && [ "$REPLAN_ON_B2" = 1 ]; then
    log "$c: own-plan |F| above 10x the final |F|: one --replan solve of the valley segment at the solved state"
    pilot "${j%.json}.npz" "$d/replan" "${tag}r" "$M" "$cap" "$c" --replan
    if [ -n "$DRY" ]; then j="$d/replan/${tag}r_D<d>_M$M.json"; else j=$(rec_of "$d/replan" "${tag}r" "$M"); fi
    check "${j%.json}.npz" "$j" "$d/replan/planchk"
  fi
  [ "$PCRC" -eq 0 ] || stop "$c: point check rc $PCRC (see ${j%/*}/planchk.out)"
  spectrum "$c" "${j%.json}.npz"
  dry "$SUM case $OUT $H $c --bottom=$BOTTOM >> $OUT/summary.txt" && return 0
  line=$($SUM case "$OUT" "$H" "$c" --bottom="$BOTTOM" 2>&1); rc=$?
  if [ -f "$OUT/summary.txt" ]; then  # a rerun's line replaces the case's old one
    grep -vF "CASE $c " "$OUT/summary.txt" > "$OUT/summary.tmp"; mv "$OUT/summary.tmp" "$OUT/summary.txt"
  fi
  echo "$(stamp) $line" >> "$OUT/summary.txt"
  log "$line"
  [ $rc -eq 0 ] || stop "$c: a bar failed: $(echo "$line" | cut -c1-200)"
}
controls() {
  local v rc
  dry "$SUM controls $OUT $H >> $OUT/verdict.txt (CONTROLS yes)" && return 0
  v=$($SUM controls "$OUT" "$H" --bottom="$BOTTOM" 2>&1); rc=$?
  { echo "$(stamp) m384_summary.py controls"; echo "$v"; } >> "$OUT/verdict.txt"
  log "controls: $(echo "$v" | tail -n 1)"
  [ $rc -eq 0 ] || stop "controls: $(echo "$v" | grep -v 'fired\| ok$' | tr '\n' ';' | cut -c1-300)"
}
verdict() {
  local v rc
  dry "$SUM verdict $OUT $H >> $OUT/verdict.txt" && { VERDICT=dry; controls; return 0; }
  v=$($SUM verdict "$OUT" "$H" --bottom="$BOTTOM" 2>&1); rc=$?
  { echo "$(stamp) m384_summary.py verdict"; echo "$v"; } >> "$OUT/verdict.txt"
  log "verdict: $(echo "$v" | tr '\n' ';' | cut -c1-500)"
  [ $rc -eq 0 ] || stop "verdict: rc $rc: $(echo "$v" | tail -n 2 | tr '\n' ';' | cut -c1-300)"
  VERDICT=$(echo "$v" | sed -n 's/^VERDICT //p' | tail -n 1)
  controls
}

[ "$BOTTOM" != none ] && { run_case B384; controls; }
run_case K384
run_case N384
verdict
log "VERDICT after K384, N384: $VERDICT"
if [ "$NULL" = 1 ]; then run_case Z384; verdict; log "VERDICT with Z384: $VERDICT"; fi
if [ "$M256" = 1 ] || { [ "$M256" = auto ] && { [ "$VERDICT" = BETWEEN ] || [ -n "$DRY" ]; }; }; then
  run_case K256; run_case N256; verdict; log "VERDICT with M 256: $VERDICT"
fi
if [ -n "$DRY" ]; then log "DRY: every step printed, nothing run"; echo "M384 dry: every step printed, nothing run"; exit 0; fi
echo "M384 yes VERDICT $VERDICT; $(grep -c ' CASE ' "$OUT/summary.txt") cases in summary.txt" | tee -a "$LOG"
exit 0
