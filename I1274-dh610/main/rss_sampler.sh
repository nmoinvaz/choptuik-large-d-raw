#!/bin/bash
# logs the main run's RSS (kB) every 30 s with the UTC time; ends with the run
P=$(pgrep -f '^/home/nathan/Source/venv-1274/bin/python -u i1274/rii.py .*rii_m320.jsonl' | head -1)
while kill -0 $P 2>/dev/null; do
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') $(awk '/VmRSS/{print $2}' /proc/$P/status) $(awk '/VmHWM/{print $2}' /proc/$P/status)" >> /home/nathan/Source/raw-1274/I1274-dh610/main/rss.log
  sleep 30
done
