#!/bin/bash
# back up every 9 minutes until after.sh ends
cd /Users/nathan/Source/out-361low2
while ! grep -qE 'after done|failed|did not finish' logs/after.log; do
  wait-arriba log --existing --pattern 'after done|failed|did not finish' $PWD/logs/after.log --timeout 9m > /dev/null 2>&1
  date -u '+%H:%M:%S'; ./backup.sh
done
