#!/bin/bash
# the step-3 pilot at D 253.06821491606533: print one EVENT line and exit when a step has run twice its predicted time (pilot253_criteria.md), when the job ends, or when commit headroom is under 12 GB; checks every 60 s
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
O=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/pilot253/D253.06821491606533
secs() { local h m s; IFS=: read h m s <<< "$1"; echo $((10#$h * 3600 + 10#$m * 60 + 10#$s)); }
while true; do
  now=$(secs "$(date -u +%H:%M:%S)")
  l=$(grep "^job rc" $O/job.log 2>/dev/null | tail -1); [ -n "$l" ] && { echo "EVENT: the job ended: $l"; exit 0; }
  if [ -s $O/kstar/run.log ]; then st=kstar; lim=1200; t0=$(head -1 $O/kstar/run.log | grep -o '([0-9:]*)' | tr -d '()')
  elif [ -s $O/tail/rls.log ]; then st=tail; lim=7800; t0=$(grep -m1 -o 'starts [0-9:]*' $O/tail/rls.log | cut -d' ' -f2)
  elif [ -s $O/rls13/rls.log ]; then st=rls13; lim=1560; t0=$(grep -m1 -o 'starts [0-9:]*' $O/rls13/rls.log | cut -d' ' -f2)
  elif [ -s $O/rls/rls.log ]; then st=rls; lim=1320; t0=$(grep -m1 -o 'starts [0-9:]*' $O/rls/rls.log | cut -d' ' -f2)
  else st=pre; lim=120; t0=$(grep -m1 -o '^start [0-9-]* [0-9:]*' $O/pre.log 2>/dev/null | cut -d' ' -f3); fi
  if [ -n "$t0" ]; then el=$((now - $(secs $t0))); [ $el -lt 0 ] && el=$((el + 86400)); [ $el -gt $lim ] && { echo "EVENT: step $st has run $((el / 60)) min, twice its prediction is $((lim / 60)) min"; exit 0; }; fi
  head=$(tail -1 /c/Users/nathan/Source/i1177-run/commit.log 2>/dev/null | grep -o "headroom_GB=[0-9.]*" | cut -d= -f2)
  [ -n "$head" ] && awk -v h="$head" 'BEGIN { exit !(h < 12) }' && { echo "EVENT: commit headroom $head GB"; exit 0; }
  sleep 60
done
