#!/bin/bash
# #1177 rerun: print one EVENT line and exit when a point's current step has run twice its predicted time (predicted_times.md);
# checks every 60 s. Stage start = the first "starts HH:MM:SS" of that stage's log (UTC, today).
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
R=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun
secs() { local h m s; IFS=: read h m s <<< "$1"; echo $((10#$h * 3600 + 10#$m * 60 + 10#$s)); }
while true; do
  now=$(secs "$(date -u +%H:%M:%S)")
  for D in 259.903 259.0; do
    O=$R/D$D
    grep -q "^job rc" $O/job.log 2>/dev/null && continue
    # stage, log with the first start time, limit in seconds (2 x predicted)
    if [ -s $O/kstar/run.log ]; then st=kstar; lim=1680; t0=$(head -1 $O/kstar/run.log | grep -o '([0-9:]*)' | tr -d '()')
    elif [ -s $O/tail/rls.log ]; then st=tail; lim=10800; t0=$(grep -m1 -o 'starts [0-9:]*' $O/tail/rls.log | cut -d' ' -f2)
    elif [ -s $O/rls13/rls.log ]; then st=rls13; lim=1440; t0=$(grep -m1 -o 'starts [0-9:]*' $O/rls13/rls.log | cut -d' ' -f2)
    elif [ -s $O/rls/rls.log ]; then st=rls; lim=1440; t0=$(grep -m1 -o 'starts [0-9:]*' $O/rls/rls.log | cut -d' ' -f2)
    else st=pre; lim=120; t0=$(grep -m1 -o '^start [0-9-]* [0-9:]*' $O/pre.log | cut -d' ' -f3); fi
    [ -n "$t0" ] || continue
    el=$((now - $(secs $t0))); [ $el -lt 0 ] && el=$((el + 86400))
    if [ $el -gt $lim ]; then echo "EVENT: D $D step $st has run $((el / 60)) min, twice its prediction is $((lim / 60)) min"; exit 0; fi
  done
  sleep 60
done
