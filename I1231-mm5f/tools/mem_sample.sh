#!/bin/bash
# samples the summed RSS (GB) and CPU (%) of the lift processes every 60 s into out/mem.log; ends when no lift runs
O=$HOME/Source/choptuik-large-d-raw/I1231-mm5f/out
while pgrep -f "highm_check.py lift" >/dev/null; do
  ps -axo rss,pcpu,command | awk -v t="$(date -u +%H:%M:%S)" '/highm_check.py lift/ && !/awk/ {r+=$1; c+=$2; n++} END {printf "%s rss_gb %.2f cpu_pct %.0f procs %d\n", t, r/1048576, c, n}' >> $O/mem.log
  sleep 60
done
