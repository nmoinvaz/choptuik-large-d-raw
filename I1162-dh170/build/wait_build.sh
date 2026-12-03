#!/bin/bash
# exits when "build rc" is in build.log or after 5400 s from the build start; logs rustc RSS and MemAvailable each minute
B=$HOME/Source/i1162-tailP
T0=$(date -d "$(cat $B/build.start)" +%s)
peak=0
while true; do
  now=$(date +%s)
  rss=$(ps -eo rss,args | awk '/[r]ustc --crate-name _hpkernel/ {print $1}' | head -1); rss=${rss:-0}
  [ "$rss" -gt "$peak" ] && peak=$rss
  av=$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)
  echo "$(date -u +%H:%M:%S) rustc_rss_mb $((rss/1024)) peak_mb $((peak/1024)) memavail_mb $av" >> $B/build_mem.log
  if grep -q '^build rc' $B/build.log; then echo "build ended: $(grep '^build rc' $B/build.log) at $(date -u +%H:%M:%S) UTC, elapsed $((now-T0)) s, rustc peak $((peak/1024)) MB"; exit 0; fi
  if [ $((now-T0)) -ge 5400 ]; then echo "build cap 5400 s reached at $(date -u +%H:%M:%S) UTC; still running"; exit 3; fi
  sleep 60
done
