#!/bin/bash
# Runs the #354 review (solver/proof/review_354/review.py) and its three controls; logs land beside this script.
# Usage: CODE=<choptuik-large-d checkout> PY=<python with mpmath> bash run_i354.sh
set -u
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$CODE/solver/proof/review_354"
nice -n 10 "$PY" review.py --config=all --json="$OUT/review_all.json" > "$OUT/review_all.log" 2>&1
echo "review_all exit $?" | tee "$OUT/exit_codes.txt"
for m in m0 drop_mu_m sign; do
  nice -n 10 "$PY" review.py --config=all --mutate=$m --json="$OUT/review_mutate_$m.json" > "$OUT/review_mutate_$m.log" 2>&1
  echo "mutate=$m exit $?" | tee -a "$OUT/exit_codes.txt"
done
