#!/bin/bash
# t5's m396: a per-process sample every 10 min into sampler_factor.txt, until pid 2702 (the run's python) is gone.
# top -l 1 reads 0.0 % CPU for every process (no baseline), so each sample is the second of top -l 2 -s 2.
F=/Users/nathan/Source/choptuik-large-d-raw/I1274-macm3/d30965625_m320_h22
PID=2702
while kill -0 $PID 2> /dev/null; do
  {
    echo "=== $(date -u '+%Y-%m-%d %H:%M:%S') UTC"
    uptime
    top -l 2 -s 2 -o cpu -n 8 -stats pid,cpu,threads,mem,command | awk '/^Processes/{n++} n==2'
    ps -o pid,pcpu,rss,etime -p $PID
  } >> $F/sampler_factor.txt
  sleep 600
done
echo "=== $(date -u '+%Y-%m-%d %H:%M:%S') UTC sampler ends: pid $PID is gone" >> $F/sampler_factor.txt
