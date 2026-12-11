#!/usr/bin/env bash
# usage: sched2.sh QUEUE_FILE POOL   runs the lines (NAME COMMAND...) with run_job.sh while fewer than POOL python3 -I processes run in total
f=$1; pool=$2
while IFS= read -r line; do
  [ -z "$line" ] && continue
  while [ "$(pgrep -fc 'python3 -I')" -ge "$pool" ]; do sleep 3; done
  nohup ~/outac75c/scripts/run_job.sh $line > /dev/null 2>&1 &
  sleep 5
done < "$f"
