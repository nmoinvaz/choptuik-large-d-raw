#!/usr/bin/env bash
# usage: sched.sh QUEUE_FILE POOL   starts the lines of QUEUE_FILE (NAME ARGS for count_job.sh) one by one while fewer than POOL
# euler_nonradial_checks.py processes run (the locator queue holds the 4th slot)
f=$1; pool=$2
while IFS= read -r line; do
  [ -z "$line" ] && continue
  while [ "$(pgrep -fc 'python3 -I solver/harmony/implosion/euler_nonradial_checks.py')" -ge "$pool" ]; do sleep 3; done
  nohup ~/outac75c/scripts/count_job.sh $line > /dev/null 2>&1 &
  sleep 4
done < "$f"
