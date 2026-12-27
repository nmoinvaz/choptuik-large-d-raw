#!/bin/bash
# polish the converted M 32 states, two at a time on 2 threads: bash polall.sh D D ...
cd /home/nathan/Source/out-1331rates
for d in "$@"; do
  TH=2 timeout 3600 bash solve_t.sh states/n${d}_M32.rts states/q${d}_M32.rts > logs/pol${d}.log 2>&1
done
echo "polall $* done $(date -u +%T)" >> logs/polall.out
