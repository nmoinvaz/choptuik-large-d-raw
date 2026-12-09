#!/bin/bash
# every 10 s: summed RSS (GB) of processes whose command mentions the worktree or cargo/rustc, and free+inactive+speculative (GB)
W=$1; OUT=$2; pg=$(sysctl -n hw.pagesize)
while [ ! -f "$OUT.stop" ]; do
  rss=$(ps -axo rss=,command= | grep -E "rustc|cargo|maturin|lld|ld64|clang|$W" | grep -v grep | awk '{s+=$1} END {printf "%.2f", s/1048576}')
  big=$(ps -axo rss=,command= | grep -E "rustc|cargo|maturin|lld|ld64|clang|$W" | grep -v grep | sort -rn | head -1 | awk '{printf "%.2f", $1/1048576}')
  av=$(vm_stat | awk -v pg=$pg '/Pages free|Pages inactive|Pages speculative/ {gsub("\\.","",$NF); s+=$NF} END {printf "%.2f", s*pg/1073741824}')
  echo "$(date -u +%H:%M:%S) rss_sum_gb $rss largest_gb $big avail_gb $av" >> "$OUT"
  sleep 10
done
