#!/bin/bash
# I430 step 5: gamma-validate, gamma-planted, gamma-real and the four controls (each seconds to a minute).
REPO=$HOME/Source/choptuik-430
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$REPO/hp" || exit 2
echo "commit $(git rev-parse HEAD) $(date -u '+%Y-%m-%d %H:%M') UTC"
run() {  # name, subcommand, mutate (may be empty), wanted FAIL-line pattern for a control
    local name=$1 cmd=$2 m=$3 pat=$4 log rc
    log="$OUT/$name.log"
    if [ -n "$m" ]; then $PY fractional_powers.py $cmd --out "$OUT" --mutate=$m > "$log" 2>&1
    else $PY fractional_powers.py $cmd --out "$OUT" > "$log" 2>&1; fi
    rc=$?
    if [ -z "$m" ]; then echo "$name exit $rc"; tail -3 "$log"; return $rc; fi
    if [ $rc -eq 1 ] && grep "^FAIL" "$log" | grep -q "$pat"; then echo "control $m ($cmd): fired (exit $rc, matches $pat)"; return 0; fi
    echo "control $m ($cmd): NOT FIRED (exit $rc, wanted $pat)"; return 1
}
bad=0
run gamma_validate gamma-validate "" || { echo "gamma-validate failed, stopping"; exit 3; }
run gamma_validate_mutate-exponent gamma-validate exponent "rows out of tolerance" || bad=1
run gamma_planted gamma-planted "" ; plant=$?
run gamma_planted_mutate-null gamma-planted null "G1" || bad=1
run gamma_planted_mutate-det gamma-planted det "G3" || bad=1
run gamma_planted_mutate-exponent gamma-planted exponent "G2" || bad=1
[ $plant -eq 0 ] || { echo "gamma-planted failed (exit $plant), gamma-real not run"; exit 3; }
run gamma_real gamma-real ""; real=$?
echo "finished $(date -u '+%Y-%m-%d %H:%M') UTC, planted $plant, real $real, controls bad $bad"
[ $bad -eq 0 ] && [ $real -eq 0 ]
