#!/bin/bash
# back up every 9 minutes until queue2.sh ends
cd /Users/nathan/Source/out-361low2
while ! grep -qE 'queue2 done|^stopped|failed|did not finish' logs/queue2.log; do
  wait-arriba log --existing --pattern 'queue2 done|^stopped|failed|did not finish' $PWD/logs/queue2.log --timeout 9m > /dev/null 2>&1
  date -u '+%H:%M:%S'; ./backup.sh
done
