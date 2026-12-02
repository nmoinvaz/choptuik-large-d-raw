#!/bin/bash
# #1080 walk d, the restart at iteration 1's point on dh610 (t5n, 2026-12-02): run_d2.ps1 of I1080-win2/control_d/d2 (raw
# c33b8025) in bash, its pins, branch check and walk unchanged. Gate on available memory; a float64 M = 5 start there from
# hier_nb (--fixA --schur, seeded with row 0's harmonics); the branch check (check_d2_start.py); zero_mp's selftests; the walk
# from that start with a 24 h cap; control_check.py. Stops before the walk if any check fails. No old walk to stop here.
# Started as a systemd user unit; every python at nice 10 with one BLAS thread.
{
R=$HOME/Source/raw-i1080/I1080-dh610
D2=$R/d2
PY=$HOME/Source/venv-i1026/bin/python
MAINWT=$HOME/Source/c1080-main; X2WT=$HOME/Source/c1080-x2; WALKWT=$HOME/Source/c1080-walk
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p "$D2/logs"
step() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> "$D2/steps_d2.txt"; }
blob() { git -C "$1" hash-object --no-filters "$1/$2" | cut -c1-8; }
head8() { git -C "$1" rev-parse --short=8 HEAD; }
avail_gb() { awk '/^MemAvailable:/ {printf "%.1f", $2 / 1048576}' /proc/meminfo; }
fail() { step "STOP: $*"; echo "NOT RUN: $*" > "$D2/D2_DONE.txt"; exit 1; }
# runbn CAP_S WORKDIR OUT ERR ARGS...: python at nice 10 under timeout; sets RC (124 = cap)
runbn() { local cap=$1 wd=$2 out=$3 err=$4; shift 4; (cd "$wd" && nice -n 10 timeout "$cap" "$PY" "$@" > "$out" 2> "$err"); RC=$?; }

# pins
pinMain="$(head8 $MAINWT) $(blob $MAINWT solver/inner_stokes/hier_nb.py) $(blob $MAINWT solver/inner_stokes/hier.py) $(blob $MAINWT solver/inner_stokes/inner_nb.py)"
pinX2="$(head8 $X2WT) $(blob $X2WT solver/inner_stokes/start_path.py) $(blob $X2WT solver/inner_stokes/hier_nb.py) $(blob $X2WT solver/inner_stokes/hier.py) $(blob $X2WT solver/inner_stokes/inner_nb.py)"
pinWalk="$(head8 $WALKWT) $(blob $WALKWT solver/inner_stokes/zero_mp.py) $(blob $WALKWT solver/inner_stokes/value_mp.py) $(blob $WALKWT solver/inner_stokes/inner_mp.py)"
pinRaw="$(git -C $WALKWT hash-object --no-filters "$D2/hier_nb_fulldigits.py" | cut -c1-8) $(git -C $WALKWT hash-object --no-filters "$R/control_check.py" | cut -c1-8)"
[ "$pinMain" = "57eda12c 68b287ec b4e4d887 53374669" ] || fail "main pins read '$pinMain'"
[ "$pinX2" = "10a5854f 3788474f 30a15592 2e5461a2 53374669" ] || fail "x2 pins read '$pinX2'"
[ "$pinWalk" = "73dcf243 1077ea0e 56bb4856 563bc062" ] || fail "walk pins read '$pinWalk'"
[ "$pinRaw" = "64363623 483e9871" ] || fail "raw pins read '$pinRaw'"
[ -e "$D2/control_walk_d2.jsonl" ] && fail "control_walk_d2.jsonl exists"
"$PY" "$D2/check_d2_start.py" selftest > "$D2/logs/selftest_check_d2_start.txt" 2>&1; sc=$?
[ $sc -eq 0 ] || fail "check_d2_start selftest exit $sc"
step "pins ok: main $pinMain; x2 $pinX2; walk $pinWalk; raw $pinRaw; check_d2_start selftest exit 0; python $($PY -c 'import sys; print(sys.version.split()[0])'); gate: available memory >= 20 GB twice 30 s apart (now $(avail_gb) GB)"

# gate
t0=$(date +%s); okc=0
while [ $okc -lt 2 ]; do
  if awk -v a="$(avail_gb)" 'BEGIN {exit !(a >= 20)}'; then okc=$((okc + 1)); else okc=0; fi
  [ $okc -lt 2 ] && sleep 30
  [ $(( $(date +%s) - t0 )) -gt 28800 ] && fail "gate timeout, available memory stayed below 20 GB for 8 h"
done
step "gate open, available memory $(avail_gb) GB"

IFS='|' read -r A0 W0 A1 W1 V0 < <("$PY" "$D2/row0_info.py" "$R/control_walk_d.jsonl")
step "row 0 point ($A0, $W0), iteration 1 point ($A1, $W1), seed v $V0"

# direct float64 start at the new point (dh370's step 1, seeded with row 0's harmonics)
export FULLDIGITS_OUT=$D2/start_direct.json
runbn 3600 "$MAINWT/solver/inner_stokes" "$D2/logs/hier_nb_d2_start.log" "$D2/logs/hier_nb_d2_start.err" \
  -u "$D2/hier_nb_fulldigits.py" 5 "$A1" "$W1" "--x=$V0" --fixA --schur --procs 2 --verbose=1 --xi1=0.2
unset FULLDIGITS_OUT
step "hier_nb direct start exit $RC"
[ $RC -eq 0 ] || fail "hier_nb direct start exit $RC"

# continuation from row 0's point to the new point: 20 steps, 40 steps, and the control that ends 0.01 in A off
spd=$X2WT/solver/inner_stokes
runbn 7200 "$spd" "$D2/logs/path_n20.log" "$D2/logs/path_n20.err" -u start_path.py 5 "$A0" "$W0" "$A1" "$W1" "--v0=$V0" --n=20 "--out=$D2/path_n20.jsonl"; rcA=$RC
runbn 7200 "$spd" "$D2/logs/path_n40.log" "$D2/logs/path_n40.err" -u start_path.py 5 "$A0" "$W0" "$A1" "$W1" "--v0=$V0" --n=40 "--out=$D2/path_n40.jsonl"; rcB=$RC
runbn 7200 "$spd" "$D2/logs/path_mut.log" "$D2/logs/path_mut.err" -u start_path.py 5 "$A0" "$W0" "$A1" "$W1" "--v0=$V0" --n=20 --mutate=end "--out=$D2/path_mut.jsonl"; rcC=$RC
step "start_path exits: n20 $rcA, n40 $rcB, mutated $rcC (0 each wanted)"
[ $rcA -eq 0 ] && [ $rcB -eq 0 ] && [ $rcC -eq 0 ] || fail "a start_path run did not exit 0"

"$PY" "$D2/check_d2_start.py" "$R/control_walk_d.jsonl" "$D2/logs/hier_nb_d2_start.log" "$D2/start_direct.json" \
  "$D2/path_n20.jsonl" "$D2/path_n40.jsonl" "$D2/path_mut.jsonl" > "$D2/check_d2_start.txt" 2>&1; rcK=$?
step "check_d2_start exit $rcK (0 = PASS): $(tail -2 "$D2/check_d2_start.txt" | tr '\n' '|')"
[ $rcK -eq 0 ] || fail "the start check did not pass"
VS=$("$PY" "$D2/solved_v.py" "$D2/start_direct.json")

# walk selftests, then the walk
(cd "$WALKWT/solver/inner_stokes" && "$PY" zero_mp.py selftest > "$D2/logs/selftest_zero_mp_d2.txt" 2>&1); s0=$?
(cd "$WALKWT/solver/inner_stokes" && "$PY" zero_mp.py selftest --mutate=sign > "$D2/logs/selftest_zero_mp_d2_mutsign.txt" 2>&1); s1=$?
step "zero_mp selftest exit $s0 (0 wanted), --mutate=sign exit $s1 (1 wanted)"
[ $s0 -eq 0 ] && [ $s1 -eq 1 ] || fail "a zero_mp selftest did not read as written"

step "walk d2 start, nice 10, cap 86400 s, v0 $VS"
runbn 86400 "$WALKWT/solver/inner_stokes" "$D2/logs/control_walk_d2.log" "$D2/logs/control_walk_d2.err" \
  -u zero_mp.py "$A1" "$W1" - "$D2/control_walk_d2.jsonl" --M=5 "--v0=$VS" --procs=3 --iters=7
if [ $RC -eq 124 ]; then
  pkill -TERM -f "control_walk_d2.jsonl" || true
  step "CAP: the walk stopped after 86400 s (timeout exit 124); its workers sent TERM"
  echo cap > "$D2/control_walk_d2.exit"; exit 3
fi
step "walk d2 exit $RC"
echo "$RC" > "$D2/control_walk_d2.exit"
"$PY" "$R/control_check.py" "$D2/logs/control_walk_d2.log" "$D2/control_walk_d2.jsonl" > "$D2/control_check_d2.txt" 2>&1; s3=$?
step "control_check exit $s3 (0 = PASS): $(head -1 "$D2/control_check_d2.txt")"
echo "walk exit $RC check exit $s3" > "$D2/D2_DONE.txt"
exit 0
}
