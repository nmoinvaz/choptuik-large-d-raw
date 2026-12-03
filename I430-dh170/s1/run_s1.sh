#!/bin/bash
# I430 step 1: planted Delta, the full run, then four controls. Each control must exit 1 and name its criteria.
REPO=$HOME/Source/choptuik-430
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$REPO/hp" || exit 2
echo "commit $(git rev-parse HEAD) $(date -u '+%Y-%m-%d %H:%M') UTC"
$PY fractional_powers.py planted-delta --out "$OUT" > "$OUT/planted_delta.log" 2>&1
full=$?
echo "full run exit $full"
tail -3 "$OUT/planted_delta.log"
bad=0
for spec in sign:R1 se:R3,C2 noterm:R4 proj:FAIL; do
    m=${spec%%:*}; want=${spec#*:}
    $PY fractional_powers.py planted-delta --out "$OUT" --mutate=$m > "$OUT/planted_delta_mutate-$m.log" 2>&1
    rc=$?
    ok=1
    [ $rc -eq 1 ] || ok=0
    IFS=, read -ra names <<< "$want"
    for n in "${names[@]}"; do grep "FAIL" "$OUT/planted_delta_mutate-$m.log" | grep -q "$n" || ok=0; done
    if [ $ok -eq 1 ]; then echo "control $m: fired (exit $rc, names $want)"; else echo "control $m: NOT FIRED (exit $rc, wanted $want)"; bad=1; fi
done
echo "finished $(date -u '+%Y-%m-%d %H:%M') UTC, full run exit $full, controls bad $bad"
[ $full -eq 0 ] && [ $bad -eq 0 ]
