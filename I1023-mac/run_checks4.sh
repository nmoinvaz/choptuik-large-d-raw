#!/bin/bash
# The recorded four-hold checks of rt_held.py (#1023): set4, iso4, iso4_2 and their controls.
# Usage: bash run_checks4.sh WORKTREE   (writes logs/<name>.log and logs/<name>.exit beside this script)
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
run planted_set4 --planted set4 --out "$HERE/planted.jsonl"
run planted_set4_wrongdir --planted set4 --mutate=wrongdir --out "$HERE/planted.jsonl"
run planted_iso4 --planted iso4 --out "$HERE/planted.jsonl"
run planted_iso4_delta0 --planted iso4 --mutate=delta0 --out "$HERE/planted.jsonl"
run planted_iso4_2 --planted iso4_2 --out "$HERE/planted.jsonl"
