#!/bin/bash
# t5's m412 and m414: once a minute, if the 1-min load is above 9, append the time, the load, the run's thread count
# and how many of its threads are runnable, and the top 6 processes by CPU to load_top.log. Records only.
F=$HOME/Source/choptuik-large-d-raw/I1297-macm3/bench
while pgrep -f "run_benc[h].sh" > /dev/null; do
  l=$(sysctl -n vm.loadavg | awk '{print $2}')
  if awk -v l=$l 'BEGIN {exit !(l > 9)}'; then
    pid=$(pgrep -f "bench_ste[p].py step" | while read q; do ps -o comm= -p $q | grep -q "Python$" && echo $q; done | tail -n 1)
    th="no run"
    if [ -n "$pid" ]; then
      th="pid $pid threads/runnable $(ps -M -p $pid | awk 'NR>1{n++; if ($0 ~ / R /) r++} END{print n, r+0}')"
    fi
    { echo "$(date -u +%H:%M:%S) load $l $th"; ps -Ao pcpu,pid,etime,comm -r | head -7; echo; } >> $F/load_top.log
  fi
  sleep 60
done
