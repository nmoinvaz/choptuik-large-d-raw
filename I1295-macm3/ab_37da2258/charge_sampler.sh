#!/bin/bash
# One line a minute: time, battery percent, battery current in mA (negative = discharging), load average.
# Runs until run_ab.sh exits.
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
while pgrep -f "bash run_ab.sh|bash run_pre5_cool.sh" > /dev/null; do
  a=$(ioreg -rn AppleSmartBattery | awk -F'= ' '/"InstantAmperage"/ {v=$2; if (v > 9223372036854775807) v -= 18446744073709551616; printf "%d", v; exit}')
  c=$(ioreg -rn AppleSmartBattery | awk -F'= ' '/"CurrentCapacity"/ {printf "%d", $2; exit}')
  echo "$(date -u +%H:%M:%S) pct $c mA $a load $(sysctl -n vm.loadavg)" >> $F/charge.log
  sleep 60
done
