#!/bin/bash
# Lemma S(3) and lemma 6b0(3), independent review (#354 part 2a; notes/P2_remaining.md 9).
# Code: solver/proof/review_354/sector_m3/ of choptuik-large-d, branch wip/i354-sector-m3, commit 265640aa.
# Usage: run_sector_m3.sh <path of review_354/sector_m3> <python>
set -u
CODE=$1
PY=$2
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$CODE" || exit 2
: > "$OUT/exit_codes.txt"
run() {
    local name=$1; shift
    nice -n 10 "$PY" review.py "$@" --json="$OUT/$name.json" > "$OUT/$name.log" 2>&1
    local rc=$?
    echo "$name $rc" >> "$OUT/exit_codes.txt"
}
run review --scan
for m in coef drop rp sector series; do
    run "review_mutate_$m" --mutate=$m
done
cat "$OUT/exit_codes.txt"
