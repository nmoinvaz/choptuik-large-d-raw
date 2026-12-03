#!/bin/bash
# I430 step 2: real-delta, the planted calibration of its reading, then three controls (regrade of the stored rows).
REPO=$HOME/Source/choptuik-430
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$REPO/hp" || exit 2
echo "commit $(git rev-parse HEAD) $(date -u '+%Y-%m-%d %H:%M') UTC"
$PY fractional_powers.py real-delta --out "$OUT" > "$OUT/real_delta.log" 2>&1
real=$?
echo "real-delta exit $real"
$PY fractional_powers.py planted-verdict --out "$OUT" > "$OUT/planted_verdict.log" 2>&1
full=$?
echo "planted-verdict exit $full"
tail -6 "$OUT/planted_verdict.log"
bad=0
for spec in always:CAL1 never:CAL2 se:E; do
    m=${spec%%:*}; n=${spec#*:}
    $PY fractional_powers.py planted-verdict --out "$OUT" --mutate=$m > "$OUT/planted_verdict_mutate-$m.log" 2>&1
    rc=$?
    if [ $rc -eq 1 ] && grep "FAIL" "$OUT/planted_verdict_mutate-$m.log" | grep -q "$n"; then
        echo "control $m: fired (exit $rc, names $n)"
    else
        echo "control $m: NOT FIRED (exit $rc, wanted $n)"; bad=1
    fi
done
echo "finished $(date -u '+%Y-%m-%d %H:%M') UTC, real exit $real, planted exit $full, controls bad $bad"
[ $real -eq 0 ] && [ $bad -eq 0 ]
