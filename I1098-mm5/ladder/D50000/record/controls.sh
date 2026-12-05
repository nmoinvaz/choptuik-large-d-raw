#!/usr/bin/env bash
# Makes D 50000's ladder record and runs its controls (README.md has the bars). Needs bash.
#   bash controls.sh <checkout of wip/i1098-record-mm5 at 10baf9e9> <raw-repo checkout holding I1098-mm5, I1146-mm5, I1098-mac-a> \
#        <python with mpmath, numpy> <site dir of the far points' hpkernel> <new empty output dir>
# Prints one line per control and, when run apart from the stored folder, "same" or "DIFFERS" for each output against the
# stored copy. Exit 0 when every control holds and every output is the same.
set -u
CODE=$1; RAW=$2; PY=$3; SITE=$4; OUT=$5
S=$(cd "$(dirname "$0")" && pwd)
D=$RAW/I1098-mm5/ladder/D50000; H=$RAW/I1146-mm5/h19fix2; M=$RAW/I1098-mac-a/ladder_records/D10000
mkdir -p "$OUT/controls" "$OUT/unpatched" || exit 1
bad=0
want() { if [ "$1" != "$2" ]; then echo "FAIL  $3: exit $1, wanted $2"; bad=1; else echo "ok    $3 (exit $1)"; fi; }

blob() { # path blob
  [ "$(git hash-object "$1")" = "$2" ] || { echo "FAIL  input blob $1"; exit 1; }
}
blob $D/tail/release_ls.jsonl 82f661503633e4d9bb163f22d4b29985a4d18960
blob $D/tail/h13_M48_ph.npz bbf5929b95dd34acf1e88d648ad74f16b4a10908
blob $D/tail/release_ls_h23_D50000.0000.npz 9677634def0ddfacd6e6b0b793c88bb89b0b1910
blob $D/kstar_r/kstar.json 1c190196d82de8f44795ca633251064a9bc461c9
blob $H/release_ls.jsonl 544940b943d32c250c4a3c1822279bdd028cc35d
blob $H/release_ls_h19_D50000.0000.npz b984b1d115b69c9087f3c58dbc6a037848423921
blob $M/direct_s.jsonl e2c05543e839839fd6433b378651b537b723e198
blob $M/kstar.json b650930a4e2e6f22da4692ffe3ebbcad40ce278f
blob $M/tail_release_ls.jsonl db39c55b8643fb7d82d3f8f4bc431cf37f243bc9
blob $M/start.npz df52ad72f30ec51d77df4fc82b4966609a618ca7
blob $M/release_ls_h23_D10000.0000.npz d0640b4f79e54ea1d0c3e2b9633b5053b1b61b3b
echo "ok    input blobs"

# the script before the patch, beside none of its modules: form_s and octo_corrector come from the checkout
git -C "$CODE" show 24b2a3b2:hp/ladder_record.py > "$OUT/unpatched/ladder_record.py" || exit 1
run() { # <script> <args...>
  local script=$1; shift
  HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH="$SITE:$CODE/hp" \
    nice -n 10 "$PY" "$script" "$@"
}
chk() { "$PY" -I "$CODE/hp/ladder_record_check.py" "$@"; }
PATCHED=$CODE/hp/ladder_record.py; UNPATCHED=$OUT/unpatched/ladder_record.py

NOTE="D 50000 far point on mm5 (10 threads), kernel site_A_d50k (hp 16166226 built from the NK checkout, Python 16166226), \
far_point3.sh from I1088-mm5/L50000/lastnode_D50000.0000_step.npz: h5-h11 and h13 at M 32 by NK, then the M 48 tail h13..h23 \
in one release_ls call (I1098-mm5/ladder/D50000/tail, rc 0, 2026-12-03 19:08 UTC). The tail's h15 ended at release_ls's Delta \
floor (done false), so the k* stage (../kstar_r, rc 0) re-converged k* 15 (F 4.23e-58 to 2.62e-78, shift -2.115e-25). The \
#1146 h19 fix (I1146-mm5/h19fix2) started from the tail's h23 state and released h19; its h21 and h23 reached the Delta floor \
at outer 1, so err_tail carries their pending dDelta from the fix's first records."

# C: the record
run "$PATCHED" "$H/release_ls_h19_D50000.0000.npz" "$OUT/direct_s.jsonl" "$D/tail/release_ls.jsonl" "$H/release_ls.jsonl" \
  --start "$D/tail/h13_M48_ph.npz" --kstar 15 --kstar_json "$D/kstar_r/kstar.json" --note "$NOTE" > "$OUT/controls/C.log" 2>&1
want $? 0 "C made"
chk check "$OUT/direct_s.jsonl" --logs="$D/tail/release_ls.jsonl,$H/release_ls.jsonl" --kstar_json="$D/kstar_r/kstar.json" \
  > "$OUT/controls/check_C.log" 2>&1
want $? 0 "C passes the check (err_tail < 2e-26 and 5 more)"
chk check "$OUT/direct_s.jsonl" --logs="$D/tail/release_ls.jsonl,$H/release_ls.jsonl" --kstar_json="$D/kstar_r/kstar.json" \
  --err_tail_max=1e-27 > "$OUT/controls/check_C_bar1e-27.log" 2>&1
want $? 1 "C fails the check at err_tail < 1e-27 (the bar can fire)"

# 1. A: the tail alone, where the patch does not apply
AARGS=("$D/tail/release_ls_h23_D50000.0000.npz")
run "$PATCHED" "${AARGS[@]}" "$OUT/controls/A_patched.jsonl" "$D/tail/release_ls.jsonl" --start "$D/tail/h13_M48_ph.npz" \
  --kstar 15 --kstar_json "$D/kstar_r/kstar.json" --note "$NOTE" > "$OUT/controls/A_patched.log" 2>&1
run "$UNPATCHED" "${AARGS[@]}" "$OUT/controls/A_unpatched.jsonl" "$D/tail/release_ls.jsonl" --start "$D/tail/h13_M48_ph.npz" \
  --kstar 15 --kstar_json "$D/kstar_r/kstar.json" --note "$NOTE" > "$OUT/controls/A_unpatched.log" 2>&1
cmp -s "$OUT/controls/A_patched.jsonl" "$OUT/controls/A_unpatched.jsonl"; want $? 0 "A: patched and unpatched records byte-identical"

# 2. B: the unpatched script on C's inputs must fail the check
run "$UNPATCHED" "$H/release_ls_h19_D50000.0000.npz" "$OUT/controls/B_unpatched.jsonl" "$D/tail/release_ls.jsonl" "$H/release_ls.jsonl" \
  --start "$D/tail/h13_M48_ph.npz" --kstar 15 --kstar_json "$D/kstar_r/kstar.json" --note "$NOTE" > "$OUT/controls/B_unpatched.log" 2>&1
chk check "$OUT/controls/B_unpatched.jsonl" --logs="$D/tail/release_ls.jsonl,$H/release_ls.jsonl" --kstar_json="$D/kstar_r/kstar.json" \
  > "$OUT/controls/check_B.log" 2>&1
want $? 1 "B: the unpatched record (err_tail 8.22e-26) fails the check"

# 3. D 10000: the patched script re-makes a stored record from its stored inputs
DNOTE=$("$PY" -I -c "import json,sys;print(json.loads(open(sys.argv[1]).readline())['note'])" "$M/direct_s.jsonl")
D10=("$M/release_ls_h23_D10000.0000.npz")
run "$PATCHED" "${D10[@]}" "$OUT/controls/D10000_remade.jsonl" "$M/tail_release_ls.jsonl" --start "$M/start.npz" --kstar 15 \
  --kstar_json "$M/kstar.json" --note "$DNOTE" > "$OUT/controls/D10000_remade.log" 2>&1
chk compare "$OUT/controls/D10000_remade.jsonl" "$M/direct_s.jsonl" > "$OUT/controls/D10000_compare.log" 2>&1
want $? 0 "D 10000 re-made equals the stored record in every key"
run "$PATCHED" "${D10[@]}" "$OUT/controls/D10000_mutated.jsonl" "$M/tail_release_ls.jsonl" --start "$M/start.npz" --kstar 13 \
  --kstar_json "$M/kstar.json" --note "$DNOTE" > "$OUT/controls/D10000_mutated.log" 2>&1
chk compare "$OUT/controls/D10000_mutated.jsonl" "$M/direct_s.jsonl" > "$OUT/controls/D10000_compare_mutated.log" 2>&1
want $? 1 "D 10000 re-made with --kstar 13 differs from the stored record (the compare can fire)"
chk check "$M/direct_s.jsonl" --logs="$M/tail_release_ls.jsonl" --kstar_json="$M/kstar.json" --err_tail_max=3e-26 \
  > "$OUT/controls/check_D10000_stored.log" 2>&1
echo "info  the checker on D 10000's stored record at err_tail < 3e-26: exit $? (controls/check_D10000_stored.log)"

# outputs against the stored copy
if [ "$OUT" != "$S" ]; then
  for f in direct_s.jsonl controls/C.log controls/check_C.log controls/check_C_bar1e-27.log controls/A_patched.jsonl \
           controls/A_unpatched.jsonl controls/B_unpatched.jsonl controls/check_B.log controls/D10000_remade.jsonl \
           controls/D10000_compare.log controls/D10000_mutated.jsonl controls/D10000_compare_mutated.log \
           controls/check_D10000_stored.log; do
    if cmp -s "$OUT/$f" "$S/$f"; then echo "same     $f"; else echo "DIFFERS  $f"; bad=1; fi
  done
fi
exit $bad
