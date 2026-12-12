#!/bin/bash
# kills the pilot when its RSS passes 24 GB; samples every 30 s into out/mem.log
while pgrep -f "pilot.py .*seed2_D3.043350_M512" >/dev/null; do
  r=$(ps -axo rss,command | grep "pilot.py .*seed2_D3.043350_M512" | grep -v grep | grep -v timeout | awk '{s+=$1} END{print s/1048576}')
  echo "$(date -u +%T) rss_gb $r" >> $HOME/Source/choptuik-large-d-raw/I1231-mm5i/out/mem.log
  if [ "$(echo "${r:-0} > 24" | bc)" = 1 ]; then pkill -f "pilot.py .*seed2_D3.043350_M512"; echo "$(date -u +%T) killed at 24 GB" >> $HOME/Source/choptuik-large-d-raw/I1231-mm5i/out/run.log; fi
  sleep 30
done
