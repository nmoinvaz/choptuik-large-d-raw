#!/bin/bash
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
PY=/c/Users/nathan/Source/venv-i1169/Scripts/python.exe
OUT=/d/choptuik-i1098-logs/i1189_rv2
cd /d/choptuik-i1178g/hp/review || exit 1
echo "$(date -u '+%H:%M:%S') start $(git -C /d/choptuik-i1178g rev-parse --short=9 HEAD)" >> $OUT/steps.log
for n in N1 N2 N3 N4 C1; do
  ( t0=$(date +%s); $PY -X utf8 rv2_planted.py --window=67.767091 --only=$n --out=$OUT/w67 > $OUT/w67_$n.log 2>&1; echo "$(date -u +%H:%M:%S) window 67.767 $n exit $? after $(( $(date +%s) - t0 )) s" >> $OUT/steps.log ) &
done
( t0=$(date +%s); $PY -X utf8 rv2_planted.py --only=N2 --out=$OUT/old > $OUT/old_N2.log 2>&1; echo "$(date -u +%H:%M:%S) old window N2 exit $? after $(( $(date +%s) - t0 )) s" >> $OUT/steps.log ) &
wait
echo "$(date -u '+%H:%M:%S') all ended" >> $OUT/steps.log
touch $OUT/runs.done
