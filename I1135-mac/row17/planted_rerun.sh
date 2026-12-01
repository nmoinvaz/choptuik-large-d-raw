#!/bin/bash
# Re-run review/planted.py's three cases on its own generated files, with "/-" in the header path (after its opener) written "/_".
# The WORKDIR path contains "/-", which opens a nested Lean comment inside the exporter's /-! ... -/ header, so
# every case fails at "unterminated comment" before its check is reached. Only that comment line is changed.
W="$1"
S="$W/sanitized"
mkdir -p "$S"
st=0
for n in PlantedIn PlantedOut PlantedInT; do
  sed '3{s|/-|/_|g;s|^/_!|/-!|;}' "$W/$n.lean" > "$S/$n.lean"
  diff <(sed -n '4,$p' "$W/$n.lean") <(sed -n '4,$p' "$S/$n.lean") > /dev/null || { echo "$n: lines past 3 differ"; st=1; }
  out=$(lake env lean "$S/$n.lean" 2>&1); rc=$?
  echo "== $n: exit $rc"
  echo "$out" | head -4
done
exit $st
