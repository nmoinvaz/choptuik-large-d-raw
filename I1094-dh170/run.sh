#!/bin/bash
# usage: run.sh BRANCH_WORKTREE MAIN_WORKTREE RAW OUTDIR
# Runs the #1094 review's commands one after another at nice 10, one log and one exit code each in OUTDIR.
BR=$1; MN=$2; RAW=$3; OUT=$4
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p "$OUT"
n=0
run() {   # run NAME DIR CMD...
  local name=$1 dir=$2; shift 2
  n=$((n+1)); local id; id=$(printf '%02d_%s' $n "$name")
  local t0=$SECONDS
  ( cd "$dir" && nice -n 10 "$@" ) > "$OUT/$id.log" 2>&1
  local rc=$?
  echo $rc > "$OUT/$id.rc"
  echo "$id | $* | exit $rc | $((SECONDS-t0)) s" >> "$OUT/commands.txt"
}
cp "$BR/hp/data/delta_dd_lowD.csv" "$OUT/delta_dd_lowD.before.csv"
cp "$BR/hp/data/gamma_tau_lowD.csv" "$OUT/gamma_tau_lowD.before.csv"
cp "$BR/all_values.csv" "$OUT/all_values.before.csv"
H="$BR/hp"
run lowD_rebuild   "$H" $PY export_lowD.py --raw "$RAW"
run lowD_verify    "$H" $PY export_lowD.py --raw "$RAW" --verify
run lowD_mut_gamma "$H" $PY export_lowD.py --raw "$RAW" --verify --mutate=tau_gamma
run lowD_mut_sign  "$H" $PY export_lowD.py --raw "$RAW" --mutate=signchanges
run tau_check      "$H" $PY export_lowD_tau_check.py --raw "$RAW"
for m in nosign nopass noF nopivot nogamma link rootcheck; do
  run tau_check_$m "$H" $PY export_lowD_tau_check.py --raw "$RAW" --mutate=$m
done
run av_rebuild     "$BR" $PY make_all_values.py --out="$OUT/all_values.rebuilt.csv"
run dv_branch      "$H" $PY export_delta_all.py "$RAW" --verify
run dv_branch_mut  "$H" $PY export_delta_all.py "$RAW" --verify --mutate=tau_gamma
run dv_main        "$MN/hp" $PY export_delta_all.py "$RAW" --verify
run lam_branch     "$H" $PY export_delta_all.py "$RAW" --lam_screen
run lam_main       "$MN/hp" $PY export_delta_all.py "$RAW" --lam_screen
run cn_selftest    "$BR" $PY check_numbers.py --selftest
run cn_selftest_main "$MN" $PY check_numbers.py --selftest
echo done >> "$OUT/commands.txt"
