#!/bin/bash
# sched.sh LIST: run each command line of LIST in order, one at a time, when fewer than 4 python jobs of mine are running.
cd "$(dirname "$0")" || exit 1
while IFS= read -r line; do
  [ -z "$line" ] && continue
  while [ "$(pgrep -u "$USER" -x python -c)" -ge 4 ]; do sleep 5; done
  date -u "+%H:%M:%S run: $line"
  bash -c "$line"
done < "$1"
date -u "+%H:%M:%S sched done"
