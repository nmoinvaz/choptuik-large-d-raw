#!/bin/bash
# A per-process sample every 10 min into sampler.txt while the main run's python lives.
# top -l 1 reads 0.0 % CPU for every process (no baseline), so each sample is the second of top -l 2 -s 2.
F=/Users/nathan/Source/choptuik-large-d-raw/I1274-macm3/d300928125_m320_h22
while true; do
  PID=$(pgrep -f "rii.py $F/rii_m320_block " | head -n 1)
  if [ -z "$PID" ]; then break; fi
  {
    echo "=== $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
    uptime
    top -l 2 -s 2 -o cpu -n 8 -stats pid,cpu,threads,mem,command | awk '/^Processes/{n++} n==2'
    ps -o pid,pcpu,rss,etime -p $PID
    pmset -g batt | head -n 2 | tail -n 1
  } >> $F/sampler.txt
  sleep 600
done
echo "=== $(date -u '+%Y-%m-%d %H:%M:%S') UTC sampler ends: the run's python is gone" >> $F/sampler.txt
