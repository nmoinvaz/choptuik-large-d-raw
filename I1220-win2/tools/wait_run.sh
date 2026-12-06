#!/bin/bash
# foreground wait for a run in I1220-win2: returns when run.log has "end", job.log "job rc", free physical memory < 5 GB (commit.log's last line), or CAP seconds passed. usage: wait_run.sh NAME CAP_SECONDS
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
O=/c/Users/nathan/Source/raw-i1177-win2/I1220-win2/$1; CAP=${2:-540}; t0=$(date +%s)
while true; do
  grep -q "^end" $O/run.log 2>/dev/null && { echo "DONE: $(grep '^end' $O/run.log)"; exit 0; }
  l=$(awk '/^start /{s=NR} /^job rc/{r=NR; line=$0} END{if (r>s) print line}' $O/job.log 2>/dev/null); [ -n "$l" ] && { echo "JOB ENDED: $l"; exit 0; }
  fp=$(tail -1 /c/Users/nathan/Source/i1177-run/commit.log | grep -o "free_phys_GB=[0-9.]*" | cut -d= -f2)
  [ -n "$fp" ] && awk -v f="$fp" 'BEGIN { exit !(f < 5) }' && { echo "MEMORY: free physical $fp GB < 5 GB"; exit 0; }
  [ $(( $(date +%s) - t0 )) -gt $CAP ] && { echo "CAP: still running $(date -u +%H:%M:%S), free phys $fp GB"; exit 0; }
  sleep 10
done
