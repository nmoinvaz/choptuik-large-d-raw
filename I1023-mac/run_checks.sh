#!/bin/bash
# The recorded checks of rt_held.py (#1023): selftest_same and the planted cases, with their controls.
# Usage: bash run_checks.sh WORKTREE   (writes logs/<name>.log and logs/<name>.exit beside this script)
WT="$1"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY=/Users/nathan/venv-314/bin/python
cd "$WT" || exit 2
run() {
  name="$1"; shift
  nice -n 10 "$PY" solver/rt/rt_held.py "$@" > "$HERE/logs/$name.log" 2>&1
  echo $? > "$HERE/logs/$name.exit"
  echo "$name: exit $(cat "$HERE/logs/$name.exit")"
}
run selftest_same --selftest_same
run selftest_same_halfstep --selftest_same --mutate=halfstep
run planted_set --planted set --out "$HERE/planted.jsonl"
run planted_set_wrongdir --planted set --mutate=wrongdir --out "$HERE/planted.jsonl"
run planted_iso --planted iso --out "$HERE/planted.jsonl"
run planted_iso_delta0 --planted iso --mutate=delta0 --out "$HERE/planted.jsonl"
run planted_iso_mix --planted iso_mix --out "$HERE/planted.jsonl"
run planted_iso2 --planted iso2 --out "$HERE/planted.jsonl"
