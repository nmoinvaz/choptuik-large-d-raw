#!/bin/bash
# Holds run_ab.sh between runs until the battery is at MIN percent or more. run_ab.sh waits while
# any process with "bench_step" in its command line exists, so a sleeper carrying that word is the hold.
# The battery fell 2% an hour under load on a 15 W adapter; each run needs about 3.5%.
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
MIN=10
HP=""
state=holding
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') gate: $*" >> $F/gate.log; }
pct() { ioreg -rn AppleSmartBattery | awk -F'= ' '/"CurrentCapacity"/ {printf "%d", $2; exit}'; }
hold() {
  perl -e 'sleep 86400' bench_step_hold &
  HP=$!
  state=holding
  log "hold on (pid $HP), battery $(pct)%"
}
release() {
  kill $HP
  state=released
  log "hold off, battery $(pct)%"
}
hold
while pgrep -f "bash run_ab.sh" > /dev/null; do
  running=0
  pgrep -f "bench_step.py step" > /dev/null && running=1
  if [ $state = holding ] && [ $running = 0 ] && [ "$(pct)" -ge $MIN ]; then
    release
  elif [ $state = released ] && [ $running = 1 ]; then
    hold
  fi
  sleep 20
done
[ $state = holding ] && kill $HP
log "run_ab.sh gone, gate ends"
