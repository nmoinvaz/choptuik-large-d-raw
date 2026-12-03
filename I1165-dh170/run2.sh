#!/bin/bash
# usage: run2.sh NEW RAWPINNED OUT
# Step 3 of the #1165 review: regenerate on the new tree by the documented commands, one log and one exit code each.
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
run track_c_csv   "$H" $PY track_c.py csv
run track_c_real  "$H" $PY track_c.py real
run export_write  "$H" $PY export_delta_all.py "$RAW"
run export_verify "$H" $PY export_delta_all.py "$RAW" --verify
run export_mut_series "$H" $PY export_delta_all.py "$RAW" --verify --mutate=series
run lam_screen    "$H" $PY export_delta_all.py "$RAW" --lam_screen
run make_values   "$NEW" $PY make_all_values.py
run fold          "$H" $PY track_c_fold.py run --out=data/track_c_fold.json
echo done >> "$OUT/commands.txt"
