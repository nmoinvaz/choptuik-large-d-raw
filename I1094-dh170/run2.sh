#!/bin/bash
# usage: run2.sh WORKTREE RAW OUTDIR
# Second pass after the fixup of the CRLF commit into the first: rebuilds, tau_check and its mutations, all_values, selftest.
BR=$1; RAW=$2; OUT=$3
PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python
mkdir -p "$OUT"; n=0
run() { local name=$1 dir=$2; shift 2; n=$((n+1)); local id; id=$(printf '%02d_%s' $n "$name"); local t0=$SECONDS
  ( cd "$dir" && nice -n 10 "$@" ) > "$OUT/$id.log" 2>&1; local rc=$?; echo $rc > "$OUT/$id.rc"
  echo "$id | $* | exit $rc | $((SECONDS-t0)) s" >> "$OUT/commands.txt"; }
H="$BR/hp"
run lowD_rebuild "$H" $PY export_lowD.py --raw "$RAW"
( cd "$BR" && git diff --quiet -- hp/data/gamma_tau_lowD.csv hp/data/delta_dd_lowD.csv && echo 0 > "$OUT/rebuild_byte_identical.rc" || echo 1 > "$OUT/rebuild_byte_identical.rc" )
run lowD_verify "$H" $PY export_lowD.py --raw "$RAW" --verify
run lowD_mut_gamma "$H" $PY export_lowD.py --raw "$RAW" --verify --mutate=tau_gamma
run lowD_mut_sign "$H" $PY export_lowD.py --raw "$RAW" --mutate=signchanges
run tau_check "$H" $PY export_lowD_tau_check.py --raw "$RAW"
for m in nosign nopass noF nopivot nogamma link rootcheck; do run tau_check_$m "$H" $PY export_lowD_tau_check.py --raw "$RAW" --mutate=$m; done
run av_rebuild "$BR" $PY make_all_values.py --out="$OUT/all_values.rebuilt.csv"
( cmp -s "$OUT/all_values.rebuilt.csv" "$BR/all_values.csv" && echo 0 || echo 1 ) > "$OUT/all_values_byte_identical.rc"
md5sum "$OUT/all_values.rebuilt.csv" > "$OUT/all_values.rebuilt.md5"; mv "$OUT/all_values.rebuilt.csv" ~/.local/share/Trash/files/all_values.rebuilt2.csv
run dv_branch "$H" $PY export_delta_all.py "$RAW" --verify
run dv_branch_mut "$H" $PY export_delta_all.py "$RAW" --verify --mutate=tau_gamma
run cn_selftest "$BR" $PY check_numbers.py --selftest
echo done >> "$OUT/commands.txt"
