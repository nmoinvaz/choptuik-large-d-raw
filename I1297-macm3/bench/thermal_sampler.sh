#!/bin/bash
# One line a minute: the kernel's "Thermal Budget" (units not known to me; it falls as the fanless Air heats), read from
# the unified log. Records only. Runs until run_bench.sh is gone.
F=$HOME/Source/choptuik-large-d-raw/I1297-macm3/bench
while pgrep -f "run_benc[h].sh" > /dev/null; do
  b=$(/usr/bin/log show --last 4s --style compact --predicate 'eventMessage CONTAINS "Thermal Budget"' 2>/dev/null | grep -o "Thermal Budget [0-9]*" | tail -n 1)
  echo "$(date -u +%H:%M:%S) $b" >> $F/thermal.log
  sleep 60
done
