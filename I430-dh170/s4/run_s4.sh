#!/bin/bash
# I430 step 4: the real-data grids, the with-term null seeds 4-10, the verdict and its three controls.
REPO=$HOME/Source/choptuik-430
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$(cd "$(dirname "$0")" && pwd)
S3=$OUT/../s3
cd "$REPO/hp" || exit 2
echo "commit $(git rev-parse HEAD) $(date -u '+%Y-%m-%d %H:%M') UTC"
$PY fractional_powers.py grid-real --out "$OUT" > "$OUT/grid_real.log" 2>&1
real=$?
echo "grid-real exit $real"; tail -4 "$OUT/grid_real.log"
[ $real -eq 0 ] || { echo "grid-real did not finish, stopping"; exit 3; }
$PY fractional_powers.py grid-null-with --out "$OUT" > "$OUT/grid_null_with.log" 2>&1
nul=$?
echo "grid-null-with exit $nul"; tail -3 "$OUT/grid_null_with.log"
[ $nul -eq 0 ] || { echo "grid-null-with did not finish, stopping"; exit 3; }
$PY fractional_powers.py grade-real --out "$OUT" --s3 "$S3" > "$OUT/grade_real.log" 2>&1
full=$?
echo "grade-real exit $full"; tail -12 "$OUT/grade_real.log"
bad=0
for spec in baseline:B tight:N planted-null:P; do
    m=${spec%%:*}; n=${spec#*:}
    $PY fractional_powers.py grade-real --out "$OUT" --s3 "$S3" --mutate=$m > "$OUT/grade_real_mutate-$m.log" 2>&1
    rc=$?
    if [ $rc -eq 1 ] && grep "^FAIL" "$OUT/grade_real_mutate-$m.log" | grep -q "'$n'"; then
        echo "control $m: fired (exit $rc, names $n)"
    else
        echo "control $m: NOT FIRED (exit $rc, wanted $n)"; bad=1
    fi
done
echo "finished $(date -u '+%Y-%m-%d %H:%M') UTC, real $real, null $nul, grade $full, controls bad $bad"
[ $bad -eq 0 ]
