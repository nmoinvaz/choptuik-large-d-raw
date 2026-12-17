#!/bin/bash
# run_batch1.sh : batch 1 of t5's m435 diagnosis (#1153, h22). D1: renew.sh's design command (march_rn.py --build ... --at_z1, 4 threads, nice 10)
# at point 20 (W19) from its own converged state; D1b: the old recipe (build_start.sh's flags, no --at_z1) at point 20 from W17..W14, today's march_rn.py;
# D3: fblocks.py on the W58 design npz of the stopped renewal and on W58's converged state (control). Outputs only under chart2/diag_m435/.
set -u
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; D=$H/chart2/diag_m435
PY=$HOME/Source/venv-1274/bin/python; HPR=$HOME/Source/choptuik-1153r/hp; REFS=$HOME/Source/raw-1274; HPQ=$HOME/Source/choptuik-1153q/hp
LT() { "$PY" -I "$H/lane_tools.py" "$@"; }
say() { echo "$(date -u '+%H:%M:%S') $*" | tee -a "$D/diag.log"; }
design() {  # LABEL K : renew.sh's design command at point K from its own state
  local label=$1 k=$2 out=$D/$1 rc
  mkdir -p "$out"; say "$label start: point $k D $(LT dstr "$k") state $(basename "$(LT npz "$k")")"
  ( cd "$HPR" && nice -n 10 "$PY" -I -u i1153/march_rn.py --build "$out" "$(LT npz "$k")" - - "$(LT dstr "$k")" --tag "diag$label" --threads 4 --at_z1 --refs "$REFS" ) > "$out/build.out" 2>&1
  rc=$?; say "$label build rc $rc"
  "$PY" -I "$H/build_gate.py" "$out" "diag$label" --fmax 1e9 > "$out/gate.out" 2>&1; say "$label gate: $(cat "$out/gate.out" | cut -c1-400)"
}
old_recipe() {  # LABEL K : build_start.sh's build (no controls, no KEEP) at point K from points K-2, K-3, K-4, K-5
  local label=$1 k=$2 out=$D/$1 rc
  mkdir -p "$out"; say "$label start: point $k D $(LT dstr "$k"), states of points $((k-2)) $((k-3)) $((k-4)) $((k-5))"
  ( cd "$HPR" && nice -n 10 "$PY" -I -u i1153/march_rn.py --build "$out" "$(LT npz $((k-2)))" "$(LT npz $((k-3)))" "$(LT npz $((k-4)))" "$(LT dstr "$k")" --tag "diag$label" --threads 4 \
      --delta0 quad --hold_k 0 --z4 "$(LT npz $((k-5)))" --refs "$REFS" ) > "$out/build.out" 2>&1
  rc=$?; say "$label build rc $rc"
  "$PY" -I "$H/build_gate.py" "$out" "diag$label" --fmax 1e9 > "$out/gate.out" 2>&1; say "$label gate: $(cat "$out/gate.out" | cut -c1-400)"
}
blocks() {  # LABEL NPZ : fblocks.py (no --step) on a state
  local label=$1 npz=$2 rc
  say "fblocks $label start: $npz"
  ( cd "$HPQ" && nice -n 10 "$PY" -B -u i1153/fblocks.py "$npz" --threads 4 ) > "$D/fblocks_$label.out" 2>&1
  rc=$?; say "fblocks $label rc $rc"
}
case "${1:-batch1}" in
  batch1)
    design D1_W19 20 &
    old_recipe D1b_W19old 20 &
    blocks W58design "$H/chart2/W58/build/nh30909375h22wc2bs_D3.009094_M320.npz" &
    blocks W58conv "$(LT npz 59)" &
    wait; say "BATCH1 done";;
  batch2)
    design D2_W30 31 &
    design D2_W40 41 &
    design D2_W50 51 &
    wait; say "BATCH2 done";;
esac
