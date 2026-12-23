#!/bin/bash
# The points of part C in the coordinator's order, the moved start after the first one. Stops at a failed check, at less
# than  5 GiB free on C:, or at the cap, 14 h after 12-23 13:20 UTC.
powershell -NoProfile -Command "(Get-Process -Id $(cat /proc/$$/winpid)).PriorityClass='BelowNormal'"
HERE=$(cd "$(dirname "$0")" && pwd -W)
PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
export END=$(date -u -d '2026-12-24 03:20' +%s)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $HERE/run.log; }
[ $# -gt 0 ] || set -- 360 360:move 519 300 747 896
for run; do
  D=${run%:*}; MOVE=; NAME=D$D
  [ "$D" != "$run" ] && MOVE=${run#*:}
  [ "$MOVE" = move ] && NAME=D${D}_moved
  FREE=$(df -B1G --output=avail /c | tail -1 | tr -d ' ')
  [ "$FREE" -ge  6 ] || { say "STOP: $FREE GiB free on C:"; exit 4; }
  [ $(date +%s) -lt $END ] || { say "STOP: cap reached"; exit 4; }
  say "begin $NAME"
  bash $HERE/C.sh $D $MOVE; RC=$?
  [ $RC = 0 ] || { say "STOP: $NAME rc $RC"; exit $RC; }
  if [ "$MOVE" = move ]; then
    $PY $HERE/cpoint.py same $HERE/D$D $HERE/$NAME > $HERE/$NAME/same.log 2>&1 || { say "STOP: $NAME does not return to D$D's Delta"; exit 3; }
  fi
  say "done $NAME"
done
say "all done"
