#!/bin/bash
# usage: run1.sh NEW OLD RAWSUB OUT
# Step 2 of the #1165 review: the planted check on the old and the new tree with its mutations, the comparators' controls,
# then parts_rerun.sh on both trees in parallel (nice 10 each), then the comparisons. One log and one exit code per command.
NEW=$1; OLD=$2; RAWSUB=$3; OUT=$4
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p "$OUT/rerun_old" "$OUT/rerun_new"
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
run dd_check        "$NEW/hp" $PY dd_parts.py check
run dd_check_text   "$NEW/hp" $PY dd_parts.py check --mutate=text
run dd_check_source "$NEW/hp" $PY dd_parts.py check --mutate=source
run dd_check_old    "$NEW/hp" $PY dd_parts.py check --root="$OLD"
echo "controls and reruns next" >> "$OUT/commands.txt"
( bash "$OLD/hp/parts_rerun.sh" "$OUT/rerun_old" "$RAWSUB" $PY ) &
( bash "$NEW/hp/parts_rerun.sh" "$OUT/rerun_new" "$RAWSUB" $PY ) &
wait
run diff_stored     "$NEW/hp" $PY parts_diff.py "$OUT/rerun_old" "$OUT/rerun_new" --stored="$NEW/hp/data"
run diff_blind2     "$NEW/hp" $PY parts_diff.py "$OUT/rerun_old" "$OUT/rerun_old" --mutate=blind
run quoted_self     "$NEW/hp" $PY parts_quoted.py --selftest
run quoted_self_mut "$NEW/hp" $PY parts_quoted.py --selftest --mutate=absent
run quoted          "$NEW/hp" $PY parts_quoted.py "$OUT/rerun_old" "$OUT/rerun_new" --min-digits=7
run items           "$NEW/hp" $PY parts_items.py "$OUT/rerun_old" "$OUT/rerun_new"
run items_same      "$NEW/hp" $PY parts_items.py "$OUT/rerun_old" "$OUT/rerun_new" --mutate=same
echo done >> "$OUT/commands.txt"
