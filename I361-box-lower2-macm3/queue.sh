#!/bin/bash
# the intervals 7..14 of [21/6250, 1/250] cut in 16, one after another; stops at the first that does not close.
# Intervals up to e = 0.00376 on the disc 1/2000 with degree 9, above on 1/4000 with degree 11.
O=/Users/nathan/Source/out-361low2
cd $O
while ! grep -q '^end' logs/p15.log; do wait-arriba log --existing --pattern '^end' $O/logs/p15.log --timeout 30m > /dev/null 2>&1; done
grep -q '^exit 0' logs/p15.log || { echo "p15 did not close"; exit 1; }
for k in 7 8 9 10 11 12 13 14; do
  if [ $k -le 9 ]; then disc="--rdisc=1/2000 --pd=9"; else disc="--rdisc=1/4000 --pd=11"; fi
  ./drive.sh i$k interval $k --cut=16 --J=66 --Jw=160 --L=151 --ratio=11/10 $disc --centre=$O/centre_r3.json.gz --out=$O/box_r4
  echo "$(date -u '+%H:%M:%S') interval $k: $(grep -E 'closes|does not' logs/i$k.log | tail -1)"
  grep -q '^exit 0' logs/i$k.log || { echo "stopped at interval $k"; exit 1; }
done
echo all done
