#!/bin/bash
# samples the RSS of the pilot runs every 30 s into out/mem.log; only alerts (a line in out/run_all.log) when the lanes' sum passes 20 GB, never kills
O=$HOME/Source/choptuik-large-d-raw/I1153-mm5/out
while [ -n "$(pgrep -f 'python -u pilot.py .*I1153-mm5/states/seed_D')" ]; do
  tot=0
  for p in $(pgrep -f 'python -u pilot.py .*I1153-mm5/states/seed_D'); do
    r=$(ps -o rss= -p $p | awk '{printf "%.3f", $1/1048576}'); d=$(ps -o command= -p $p | sed 's/.*seed_D\([0-9.]*\)_M384.*/\1/')
    echo "$(date -u +%T) D $d rss_gb $r" >> $O/mem.log
    tot=$(awk -v a=$tot -v b=${r:-0} 'BEGIN{print a+b}')
  done
  if awk -v t=$tot 'BEGIN{exit !(t>20)}'; then echo "$(date -u +%T) ALERT lanes' RSS sum $tot GB > 20 (no process touched)" >> $O/run_all.log; fi
  sleep 30
done
