#!/bin/bash
# run_batch2.sh : batch 2 of t5's m435/m436 diagnosis (#1153, h22). D2: renew.sh's design command (march_rn.py --build ... --at_z1, 4 threads, nice 10) at
# points 31, 41, 51 (W30, W40, W50) from their own converged states, each followed by fblocks.py on its npz; and fblocks.py on D1's npz (W19, from batch 1).
# Outputs only under chart2/diag_m435/. run_batch1.sh is not changed.
set -u
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; D=$H/chart2/diag_m435
PY=$HOME/Source/venv-1274/bin/python; HPR=$HOME/Source/choptuik-1153r/hp; REFS=$HOME/Source/raw-1274; HPQ=$HOME/Source/choptuik-1153q/hp
LT() { "$PY" -I "$H/lane_tools.py" "$@"; }
say() { echo "$(date -u '+%H:%M:%S') $*" | tee -a "$D/diag.log"; }
blocks() {  # LABEL NPZ : fblocks.py (no --step) on a state
  local label=$1 npz=$2 rc
  say "fblocks $label start: $npz"
  ( cd "$HPQ" && nice -n 10 "$PY" -B -u i1153/fblocks.py "$npz" --threads 4 ) > "$D/fblocks_$label.out" 2>&1
  rc=$?; say "fblocks $label rc $rc"
}
design() {  # LABEL K : renew.sh's design command at point K from its own state, then fblocks on the result
  local label=$1 k=$2 out=$D/$1 rc
  mkdir -p "$out"; say "$label start: point $k D $(LT dstr "$k") state $(basename "$(LT npz "$k")")"
  ( cd "$HPR" && nice -n 10 "$PY" -I -u i1153/march_rn.py --build "$out" "$(LT npz "$k")" - - "$(LT dstr "$k")" --tag "diag$label" --threads 4 --at_z1 --refs "$REFS" ) > "$out/build.out" 2>&1
  rc=$?; say "$label build rc $rc"
  "$PY" -I "$H/build_gate.py" "$out" "diag$label" --fmax 1e9 > "$out/gate.out" 2>&1; say "$label gate: $(cat "$out/gate.out" | cut -c1-400)"
  [ $rc -eq 0 ] && blocks "$label" "$(ls "$out"/diag${label}s_D*_M320.npz | head -n 1)"
}
design D2_W30 31 &
design D2_W40 41 &
design D2_W50 51 &
blocks D1_W19 "$(ls "$D"/D1_W19/diagD1_W19s_D*_M320.npz | head -n 1)" &
wait; say "BATCH2 done"
