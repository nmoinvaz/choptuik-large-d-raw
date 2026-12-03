#!/bin/bash
# I430 step 3: validate the column-adding fitter (and its control), the planted 48-fit grids, three regrade controls.
REPO=$HOME/Source/choptuik-430
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$REPO/hp" || exit 2
echo "commit $(git rev-parse HEAD) $(date -u '+%Y-%m-%d %H:%M') UTC"
$PY fractional_powers.py grid-validate --out "$OUT" > "$OUT/grid_validate.log" 2>&1
val=$?
echo "grid-validate exit $val"; tail -1 "$OUT/grid_validate.log"
$PY fractional_powers.py grid-validate --out "$OUT" --mutate=exponent > "$OUT/grid_validate_mutate-exponent.log" 2>&1
rc=$?
if [ $rc -eq 1 ]; then echo "control validate exponent: fired (exit $rc)"; else echo "control validate exponent: NOT FIRED (exit $rc)"; fi
[ $val -eq 0 ] && [ $rc -eq 1 ] || { echo "validation failed, stopping"; exit 1; }
$PY fractional_powers.py grid-planted --out "$OUT" > "$OUT/grid_planted.log" 2>&1
full=$?
echo "grid-planted exit $full"; tail -6 "$OUT/grid_planted.log"
[ $full -eq 3 ] && { echo "pilot limit hit, stopping"; exit 3; }
bad=0
for spec in noterm:C1 seed2:R exponent:C1; do
    m=${spec%%:*}; n=${spec#*:}
    $PY fractional_powers.py grid-planted --out "$OUT" --mutate=$m > "$OUT/grid_planted_mutate-$m.log" 2>&1
    rc=$?
    if [ $rc -eq 1 ] && grep "FAIL" "$OUT/grid_planted_mutate-$m.log" | grep -q "$n"; then
        echo "control $m: fired (exit $rc, names $n)"
    else
        echo "control $m: NOT FIRED (exit $rc, wanted $n)"; bad=1
    fi
done
echo "finished $(date -u '+%Y-%m-%d %H:%M') UTC, validate $val, planted $full, controls bad $bad"
[ $full -eq 0 ] && [ $bad -eq 0 ]
