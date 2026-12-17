#!/bin/bash
# t5's m412: pre_5, the pre kernel's third run, after run_ab.sh has ended. Same command as pre_1; starts only
# when the battery is at 10% or more (the gate's rule).
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
S=$HOME/Source/scratch-1295
Z=$S/inputs/nh30975h22w_D3.009750_M320.npz
SHIM=$S/oldshim.py
cd $HOME/Source/ab-bench/hp || exit 9
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/run_ab.log; }
pct() { ioreg -rn AppleSmartBattery | awk -F'= ' '/"CurrentCapacity"/ {printf "%d", $2; exit}'; }
while pgrep -f "bash run_ab.sh" > /dev/null; do sleep 30; done
if ! tail -n 1 $F/run_ab.log | grep -q "all done"; then log "stop: run_ab.sh did not end with all done, pre_5 not started"; exit 3; fi
r=pre_5
tries=0
while [ "$(pct)" -lt 10 ] || pgrep -f "rii.py|bench_step|rustc|cargo|maturin" > /dev/null; do
  tries=$((tries+1))
  if [ $tries -gt 360 ]; then log "stop: $r waited 2 h for the battery or another job"; exit 5; fi
  sleep 20
done
echo "$(date -u '+%Y-%m-%d %H:%M:%S') gate: pre_5 released, battery $(pct)%" >> $F/gate.log
log "start $r load $(sysctl -n vm.loadavg) battery $(pmset -g batt | tail -1 | cut -c1-80)"
( while true; do
    b=$(pmset -g batt | tail -1 | tr '\t' ' ' | cut -c25-90)
    echo "$(date -u +%H:%M:%S) $(sysctl -n vm.loadavg) $b" >> $F/load_$r.log
    p=$(echo "$b" | grep -o '[0-9]*%' | head -1 | tr -d '%')
    if echo "$b" | grep -q discharging && [ -n "$p" ] && [ "$p" -le 3 ]; then
      echo "$(date -u '+%Y-%m-%d %H:%M:%S') battery guard: $b, killing $r" >> $F/run_ab.log
      pkill -f "bench_step.py step"
    fi
    sleep 60
  done ) &
LP=$!
caffeinate -is /usr/bin/time -l nice -n 10 perl -e 'alarm 10800; exec @ARGV' $HOME/Source/venv-ab-pre/bin/python $SHIM i1295/bench_step.py step $F/$r $Z --threads 6 --match out --plan stored > $F/$r.log 2>&1
rc=$?
kill $LP
log "end $r rc $rc"
echo $rc > $F/$r.exit
if [ $rc != 0 ]; then log "stop: $r failed"; exit 6; fi
PY=$HOME/Source/venv-ab-post/bin/python
$PY i1295/bench_step.py compare $F/pre_4 $F/pre_5 > $F/compare_pre45.log 2>&1; echo "rc $?" >> $F/compare_pre45.log
log "pre_5 done"
