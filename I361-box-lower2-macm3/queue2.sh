#!/bin/bash
# after after.sh and the center: the 5 intervals of [41/10000, 21/5000]; stops at the first failure
O=/Users/nathan/Source/out-361low2
cd $O
while ! grep -qE 'after done|failed|did not finish' logs/after.log; do wait-arriba log --existing --pattern 'after done|failed|did not finish' $O/logs/after.log --timeout 60m > /dev/null 2>&1; done
grep -q 'after done' logs/after.log || { echo "after.sh did not finish"; exit 1; }
while ! grep -q '^exit' logs/centre_r5.log; do wait-arriba log --existing --pattern '^exit' $O/logs/centre_r5.log --timeout 60m > /dev/null 2>&1; done
grep -q '^exit 0' logs/centre_r5.log || { echo "center failed"; exit 1; }
for k in 0 1 2 3 4; do
  ./drive.sh m$k interval $k --cut=5 --J=66 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/8000 --pd=11 --centre=$O/centre_r5.json.gz --out=$O/box_r6
  echo "$(date -u '+%H:%M:%S') m$k: $(grep '^exit' logs/m$k.log)"
  grep -q '^exit 0' logs/m$k.log || { echo "stopped at $k"; exit 1; }
done
echo queue2 done
