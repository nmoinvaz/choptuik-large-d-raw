#!/bin/bash
# usage: run3.sh NEW RAWPINNED OUT
# Step 3 of the #1165 review, second half: the rest of update_delta.py's documented checks, then the number checks.
NEW=$1; RAW=$2; OUT=$3
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p "$OUT"
n=0
run() {   # run NAME DIR CMD...
  local name=$1 dir=$2; shift 2
  n=$((n+1)); local id; id=$(printf '%02d_%s' $n "$name")
  local t0=$SECONDS; local d0; d0=$(date -u '+%H:%M:%S')
  ( cd "$dir" && nice -n 10 "$@" ) > "$OUT/$id.log" 2>&1
  local rc=$?
  echo $rc > "$OUT/$id.rc"
  echo "$id | $* | exit $rc | start $d0 UTC | $((SECONDS-t0)) s" >> "$OUT/commands.txt"
}
H="$NEW/hp"
run interp_check     "$H" $PY export_delta_all.py "$RAW" --interp_check
run interp_mut       "$H" $PY export_delta_all.py "$RAW" --interp_check --mutate=interp
run lam_mut_lam      "$H" $PY export_delta_all.py "$RAW" --lam_screen --mutate=lam
run lam_mut_lampred  "$H" $PY export_delta_all.py "$RAW" --lam_screen --mutate=lam_pred
run compare_pub      "$H" $PY compare_published.py
run compare_gamma    "$H" $PY compare_gamma_published.py
run track_c_planted  "$H" $PY track_c.py planted
run cn_full          "$NEW" $PY check_numbers.py
run cn_selftest      "$NEW" $PY check_numbers.py --selftest
echo done >> "$OUT/commands.txt"
