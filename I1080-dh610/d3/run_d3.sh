#!/bin/bash
# #1080 walk d3 (t5n, 2026-12-03): walk d2's rows one at a time, each from a hier_nb start. d2's own iteration 1 (plain Newton
# from row 0's harmonics, 31 decades from the root there, I1080 comment 7370645964) is the stall that stopped win2's walk d.
# For each row k: the d2 start recipe at the point row k-1 stepped to (hier_nb direct start seeded with row k-1's harmonics, the
# 20- and 40-step continuations, the mutated-path control, check_d2_start.py C0-C3), then zero_mp.py --iters=0 from that start.
# k = 1 takes d2's row 0 as the previous row. Pins and scripts are d2's, unchanged. Stops at 'located', after row KMAX, or at
# the first failed check. Started as a systemd user unit; every python at nice 10 with one BLAS thread.
{
R=$HOME/Source/raw-i1080/I1080-dh610
D2=$R/d2
D3=$R/d3
PY=$HOME/Source/venv-i1026/bin/python
MAINWT=$HOME/Source/c1080-main; X2WT=$HOME/Source/c1080-x2; WALKWT=$HOME/Source/c1080-walk
KMAX=${KMAX:-5}
WALKCAP=${WALKCAP:-21600}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p "$D3/logs"
step() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> "$D3/steps_d3.txt"; }
blob() { git -C "$1" hash-object --no-filters "$1/$2" | cut -c1-8; }
head8() { git -C "$1" rev-parse --short=8 HEAD; }
avail_gb() { awk '/^MemAvailable:/ {printf "%.1f", $2 / 1048576}' /proc/meminfo; }
fail() { step "STOP: $*"; echo "NOT RUN: $*" > "$D3/D3_DONE.txt"; exit 1; }
# runbn CAP_S WORKDIR OUT ERR ARGS...: python at nice 10 under timeout; sets RC (124 = cap)
runbn() { local cap=$1 wd=$2 out=$3 err=$4; shift 4; (cd "$wd" && nice -n 10 timeout "$cap" "$PY" "$@" > "$out" 2> "$err"); RC=$?; }

pinMain="$(head8 $MAINWT) $(blob $MAINWT solver/inner_stokes/hier_nb.py) $(blob $MAINWT solver/inner_stokes/hier.py) $(blob $MAINWT solver/inner_stokes/inner_nb.py)"
pinX2="$(head8 $X2WT) $(blob $X2WT solver/inner_stokes/start_path.py) $(blob $X2WT solver/inner_stokes/hier_nb.py) $(blob $X2WT solver/inner_stokes/hier.py) $(blob $X2WT solver/inner_stokes/inner_nb.py)"
pinWalk="$(head8 $WALKWT) $(blob $WALKWT solver/inner_stokes/zero_mp.py) $(blob $WALKWT solver/inner_stokes/value_mp.py) $(blob $WALKWT solver/inner_stokes/inner_mp.py)"
pinRaw="$(git -C $WALKWT hash-object --no-filters "$D2/hier_nb_fulldigits.py" | cut -c1-8) $(git -C $WALKWT hash-object --no-filters "$R/control_check.py" | cut -c1-8)"
[ "$pinMain" = "57eda12c 68b287ec b4e4d887 53374669" ] || fail "main pins read '$pinMain'"
[ "$pinX2" = "10a5854f 3788474f 30a15592 2e5461a2 53374669" ] || fail "x2 pins read '$pinX2'"
[ "$pinWalk" = "73dcf243 1077ea0e 56bb4856 563bc062" ] || fail "walk pins read '$pinWalk'"
[ "$pinRaw" = "64363623 483e9871" ] || fail "raw pins read '$pinRaw'"
[ -s "$D2/control_walk_d2.jsonl" ] || fail "d2's row 0 is missing"
[ -e "$D3/rows_d3.jsonl" ] && fail "rows_d3.jsonl exists"
"$PY" "$D2/check_d2_start.py" selftest > "$D3/logs/selftest_check_d2_start.txt" 2>&1; sc=$?
[ $sc -eq 0 ] || fail "check_d2_start selftest exit $sc"
(cd "$WALKWT/solver/inner_stokes" && "$PY" zero_mp.py selftest > "$D3/logs/selftest_zero_mp.txt" 2>&1); s0=$?
(cd "$WALKWT/solver/inner_stokes" && "$PY" zero_mp.py selftest --mutate=sign > "$D3/logs/selftest_zero_mp_mutsign.txt" 2>&1); s1=$?
[ $s0 -eq 0 ] && [ $s1 -eq 1 ] || fail "a zero_mp selftest did not read as written ($s0, $s1)"
step "pins ok: main $pinMain; x2 $pinX2; walk $pinWalk; raw $pinRaw; selftests: check_d2_start $sc, zero_mp $s0 (0 wanted), --mutate=sign $s1 (1 wanted); KMAX $KMAX, walk cap $WALKCAP s; available memory $(avail_gb) GB"
awk -v a="$(avail_gb)" 'BEGIN {exit !(a >= 20)}' || fail "available memory $(avail_gb) GB, below 20 GB"

spd=$X2WT/solver/inner_stokes
for k in $(seq 1 "$KMAX"); do
  K=$D3/k$k; mkdir -p "$K/logs"
  if [ "$k" -eq 1 ]; then head -1 "$D2/control_walk_d2.jsonl" > "$K/prev.jsonl"; else tail -1 "$D3/k$((k - 1))/row.jsonl" > "$K/prev.jsonl"; fi
  IFS='|' read -r A0 W0 A1 W1 V0 < <("$PY" "$D2/row0_info.py" "$K/prev.jsonl")
  step "k $k: previous point ($A0, $W0), next point ($A1, $W1), seed v $V0"

  FULLDIGITS_OUT=$K/start_direct.json runbn 3600 "$MAINWT/solver/inner_stokes" "$K/logs/hier_nb_start.log" "$K/logs/hier_nb_start.err" \
    -u "$D2/hier_nb_fulldigits.py" 5 "$A1" "$W1" "--x=$V0" --fixA --schur --procs 2 --verbose=1 --xi1=0.2
  step "k $k: hier_nb direct start exit $RC"
  [ $RC -eq 0 ] || fail "k $k: hier_nb direct start exit $RC"

  for t in n20:--n=20 n40:--n=40 mut:--n=20; do                # the three continuations run side by side
    tag=${t%%:*}; extra=${t#*:}; mut=""; [ "$tag" = mut ] && mut="--mutate=end"
    ( cd "$spd" && nice -n 10 timeout 7200 "$PY" -u start_path.py 5 "$A0" "$W0" "$A1" "$W1" "--v0=$V0" "$extra" $mut "--out=$K/path_$tag.jsonl" \
        > "$K/logs/path_$tag.log" 2> "$K/logs/path_$tag.err"; echo $? > "$K/logs/path_$tag.rc" ) &
  done
  wait
  rcs="$(cat "$K/logs/path_n20.rc") $(cat "$K/logs/path_n40.rc") $(cat "$K/logs/path_mut.rc")"
  step "k $k: start_path exits (n20 n40 mutated): $rcs (0 each wanted)"
  [ "$rcs" = "0 0 0" ] || fail "k $k: a start_path run did not exit 0 ($rcs)"

  "$PY" "$D2/check_d2_start.py" "$K/prev.jsonl" "$K/logs/hier_nb_start.log" "$K/start_direct.json" \
    "$K/path_n20.jsonl" "$K/path_n40.jsonl" "$K/path_mut.jsonl" > "$K/check_start.txt" 2>&1; rcK=$?
  step "k $k: check_d2_start exit $rcK (0 = PASS): $(tail -2 "$K/check_start.txt" | tr '\n' '|')"
  [ $rcK -eq 0 ] || fail "k $k: the start check did not pass"
  VS=$("$PY" "$D2/solved_v.py" "$K/start_direct.json")

  step "k $k: walk iteration from ($A1, $W1), cap $WALKCAP s, v0 $VS"
  runbn "$WALKCAP" "$WALKWT/solver/inner_stokes" "$K/logs/walk.log" "$K/logs/walk.err" \
    -u zero_mp.py "$A1" "$W1" - "$K/row.jsonl" --M=5 "--v0=$VS" --procs=4 --iters=0
  WRC=$RC
  if [ $WRC -eq 124 ]; then pkill -TERM -f "k$k/row.jsonl" || true; fail "k $k: the walk iteration hit its cap of $WALKCAP s"; fi
  [ -s "$K/row.jsonl" ] && grep -qE '^(NOT )?located:' "$K/logs/walk.log" || fail "k $k: no row or no verdict line (exit $WRC, see $K/logs/walk.err)"
  cat "$K/row.jsonl" >> "$D3/rows_d3.jsonl"
  step "k $k: walk exit $WRC; $(grep -E '^it 0:' "$K/logs/walk.log" | cut -c1-200)"
  [ $WRC -eq 0 ] && break
done

# the pass check: d2's row 0 and every d3 row, with the last walk's log (its one verdict line)
head -1 "$D2/control_walk_d2.jsonl" | cat - "$D3/rows_d3.jsonl" > "$D3/rows_all.jsonl"
last=$(ls -d "$D3"/k* | sort -V | tail -1)
"$PY" "$R/control_check.py" "$last/logs/walk.log" "$D3/rows_all.jsonl" > "$D3/control_check_d3.txt" 2>&1; s3=$?
step "control_check exit $s3 (0 = PASS): $(head -1 "$D3/control_check_d3.txt")"
echo "last k $(basename "$last"); walk exit $WRC; check exit $s3" > "$D3/D3_DONE.txt"
exit 0
}
