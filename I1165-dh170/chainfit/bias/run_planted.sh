#!/usr/bin/env bash
# track_c.py planted at the branch (cad12fd7) and at the main before the #1165 fix (6acc54d6), nice 10, one after the other.
B=$(cd "$(dirname "$0")" && pwd)
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
for t in "choptuik-1165chain planted_new" "choptuik-1165b6acc planted_old" "choptuik-1165b0999 planted_0999"; do
  set -- $t
  cd "$HOME/Source/$1/hp" || exit 2
  date -u '+%H:%M:%S' > "$B/$2.start"
  nice -n 10 "$PY" track_c.py planted > "$B/$2.txt" 2> "$B/$2.err"
  echo $? > "$B/$2.rc"
  date -u '+%H:%M:%S' > "$B/$2.end"
done
