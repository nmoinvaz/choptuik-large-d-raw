#!/bin/bash
# queue.sh N: runs jobs/N.sh, jobs/N+1.sh, ... one at a time, waiting for each to appear
cd ~/Source/out-1328d
for ((n = $1; ; n++)); do
  wait-arriba file jobs/$n.sh > /dev/null
  echo "$(date -u '+%F %T') start $n: $(tail -1 jobs/$n.sh)" >> log/queue.log
  bash jobs/$n.sh > log/job_$n.log 2>&1
  echo "$(date -u '+%F %T') rc $? of $n" >> log/queue.log
done
