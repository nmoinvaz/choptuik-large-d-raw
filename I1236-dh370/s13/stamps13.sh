#!/bin/bash
# stamps date -u as each line appears in the log, until the .time file has its exit line
B=$HOME/Source/i1236-raw-stage/I1236-dh370/s13/m256k/s13_M256_k13
n=0
while ! grep -q '^exit' $B.time 2>/dev/null; do
  m=$(wc -l < $B.log 2>/dev/null || echo 0)
  if [ "$m" -gt "$n" ]; then
    for i in $(seq $((n+1)) $m); do echo "$(date -u '+%Y-%m-%d %H:%M:%S') line $i: $(sed -n ${i}p $B.log | cut -c1-120)"; done >> $B.stamps
    n=$m
  fi
  sleep 3
done
echo "$(date -u '+%Y-%m-%d %H:%M:%S') exit: $(tail -1 $B.time)" >> $B.stamps
