#!/bin/bash
# Sums the resident memory of the processes whose command line holds OUT, every 30 s, until PID ends.
#     bash rss_sample.sh OUT PID      writes OUT/rss.log: UTC time, processes, total GB, headroom GB (free+inactive+speculative)
O=$1; P=$2
while kill -0 $P 2>/dev/null; do
  t=$(ps -axo rss=,command= | grep -F "$O" | grep -v -E 'grep|rss_sample' | awk '{s+=$1; n++} END{printf "%d %.2f", n, s/1048576}')
  h=$(vm_stat | awk '/page size/{ps=$8} /Pages (free|inactive|speculative)/{gsub("\\.","",$3); s+=$3} END{printf "%.1f", s*ps/1e9}')
  echo "$(date -u '+%H:%M:%S') $t $h" >> $O/rss.log
  sleep 30
done
