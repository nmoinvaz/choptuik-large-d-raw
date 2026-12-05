#!/bin/bash
# #1220 third test: print one EVENT line and exit when the D 150 tail has run twice its predicted time, the k* stage likewise, the job ends, or commit headroom is under 12 GB; checks every 60 s
# usage: watch_tail1220.sh   (folder I1220-win2/D150.0_chain_rls13; the tail from the h13 state: predicted 48 min tail, 7 min k*)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
O=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2/D150.0_chain_rls13
secs() { local h m s; IFS=: read h m s <<< "$1"; echo $((10#$h * 3600 + 10#$m * 60 + 10#$s)); }
while true; do
  now=$(secs "$(date -u +%H:%M:%S)")
  l=$(awk '/^start /{s=NR} /^job rc/{r=NR; line=$0} END{if (r>s) print line}' $O/job.log 2>/dev/null); [ -n "$l" ] && { echo "EVENT: the job ended: $l"; exit 0; }
  if [ -s $O/kstar/run.log ]; then st=kstar; lim=${LIM_KSTAR:-840}; t0=$(head -1 $O/kstar/run.log | grep -o '([0-9:]*)' | tr -d '()')
  elif [ -s $O/tail/rls.log ]; then st=tail; lim=${LIM_TAIL:-5700}; t0=$(grep -m1 -o 'starts [0-9:]*' $O/tail/rls.log | cut -d' ' -f2)
  else st=resample; lim=120; t0=$(grep '^start tail continued' $O/job.log | tail -1 | grep -o ' [0-9][0-9]:[0-9][0-9]:[0-9][0-9] UTC' | cut -c2-9); fi
  if [ -n "$t0" ]; then el=$((now - $(secs $t0))); [ $el -lt 0 ] && el=$((el + 86400)); [ $el -gt $lim ] && { echo "EVENT: step $st has run $((el / 60)) min, twice its prediction is $((lim / 60)) min"; exit 0; }; fi
  head=$(tail -1 /c/Users/nathan/Source/i1177-run/commit.log 2>/dev/null | grep -o "headroom_GB=[0-9.]*" | cut -d= -f2)
  [ -n "$head" ] && awk -v h="$head" 'BEGIN { exit !(h < 12) }' && { echo "EVENT: commit headroom $head GB"; exit 0; }
  sleep 60
done
