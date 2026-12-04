#!/bin/bash
# sched_bg.sh LIST: start each line of LIST in the background when fewer than 4 python jobs of mine run (run_kf.sh's lines).
cd "$(dirname "$0")" || exit 1
while IFS= read -r line; do
  [ -z "$line" ] && continue
  while [ "$(pgrep -u "$USER" -x python -c)" -ge 4 ]; do sleep 5; done
  date -u "+%H:%M:%S start: $line"
  bash -c "$line" &
  sleep 4
done < "$1"
wait
date -u "+%H:%M:%S sched_bg done"
