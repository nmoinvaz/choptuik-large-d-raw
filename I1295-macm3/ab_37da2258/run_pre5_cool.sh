#!/bin/bash
# t5's m420: pre_5 again, from a cool start. The first pre_5 began 14 s after pre_4 ended, on a warm machine, and was
# stopped by me (attempt1_pre5_warm/). This waits until 12 min have passed since that stop, the Thermal Budget reads
# 12,000 or more (pre_4 started at 12,734, post_3 at 14,010), the battery is at 10% or more and no other job runs.
# Then the same command as pre_4, and the same-kernel compares.
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
S=$HOME/Source/scratch-1295
Z=$S/inputs/nh30975h22w_D3.009750_M320.npz
SHIM=$S/oldshim.py
cd $HOME/Source/ab-bench/hp || exit 9
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/run_ab.log; }
pct() { ioreg -rn AppleSmartBattery | awk -F'= ' '/"CurrentCapacity"/ {printf "%d", $2; exit}'; }
# The kernel logs the budget each second while it changes and stops at its cap of 65,000, so an empty window
# means the cap, provided the log was readable (its own earlier "log run" lines are in the window).
tb() {
  local o v
  o=$(/usr/bin/log show --last 2m --style compact --predicate 'eventMessage CONTAINS "Thermal Budget"' 2>/dev/null) || return
  v=$(echo "$o" | grep -o "Thermal Budget [0-9]*" | tail -n 1 | grep -o '[0-9]*$')
  if [ -n "$v" ]; then echo "$v"; elif echo "$o" | grep -q "log run noninteractively"; then echo 65000; fi
}
stop=$(date -j -u -f '%Y-%m-%d %H:%M:%S' "$(cat $F/pre5_warm_stopped_at.txt)" +%s)
r=pre_5
tries=0
while true; do
  now=$(date -u +%s)
  t=$(tb)
  if [ $((now - stop)) -ge 720 ] && [ -n "$t" ] && [ "$t" -ge 12000 ] && [ "$(pct)" -ge 10 ] \
     && ! pgrep -f "rii.py|bench_step|rustc|cargo|maturin" > /dev/null; then break; fi
  tries=$((tries+1))
  if [ $tries -gt 360 ]; then log "stop: $r waited 3 h for a cool start"; exit 5; fi
  sleep 30
done
echo "$(date -u '+%Y-%m-%d %H:%M:%S') gate: $r cool start released, battery $(pct)%, Thermal Budget $t, $(( (now - stop) / 60 )) min after the stop" >> $F/gate.log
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
$PY i1295/bench_step.py compare $F/pre_1 $F/pre_4 $F/pre_5 > $F/compare_pre145.log 2>&1; echo "rc $?" >> $F/compare_pre145.log
log "pre_5 done"
