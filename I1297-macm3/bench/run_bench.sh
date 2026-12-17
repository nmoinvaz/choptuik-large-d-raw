#!/bin/bash
# #1297 bench (t5's m425): six one-step runs on W37, order L_1 P_2 Lf_3 Lf_4 P_5 L_6, each from a cool start.
#   L  = PR #1297's head bfc3be1e, lean (the default)       ~/Source/ab-lean, venv-ab-lean
#   Lf = the same build with HP_COLS_FORM=fieldtilt
#   P  = c898bc3b, the #1295 A/B's build, venv-ab-pre, run from ab-lean/hp (bench_step gives it its chart without a grid)
# Cool start: 12 min of CPU below 40% (wait-arriba cpu; 15% was never met with macOS daemons running), the Thermal Budget at its
# cap, the battery at 10% or more.
# Stop bar (t5): after Lf_3, if L_1 > 1.10 x Lf_3, stop. Same command as the A/B's pre_4 and pre_5 otherwise.
F=$HOME/Source/choptuik-large-d-raw/I1297-macm3/bench
A=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
S=$HOME/Source/scratch-1295
Z=$S/inputs/nh30975h22w_D3.009750_M320.npz
W=$HOME/Source/ab-lean
PYL=$HOME/Source/venv-ab-lean/bin/python
PYP=$HOME/Source/venv-ab-pre/bin/python
WA=$HOME/.local/bin/wait-arriba
cd $W/hp || exit 9
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/run_bench.log; }
pct() { ioreg -rn AppleSmartBattery | awk -F'= ' '/"CurrentCapacity"/ {printf "%d", $2; exit}'; }
# The kernel logs the budget each second while it changes and stops at its cap of 65,000, so an empty window
# means the cap, provided the log was readable (its own earlier "log run" lines are in the window).
tb() {
  local o v
  o=$(/usr/bin/log show --last 2m --style compact --predicate 'eventMessage CONTAINS "Thermal Budget"' 2>/dev/null) || return
  v=$(echo "$o" | grep -o "Thermal Budget [0-9]*" | tail -n 1 | grep -o '[0-9]*$')
  if [ -n "$v" ]; then echo "$v"; elif echo "$o" | grep -q "log run noninteractively"; then echo 65000; fi
}

log "script start, wait for the build"
$WA file $F/build_lean.exit --timeout 1h > /dev/null 2>&1 || { log "stop: no build_lean.exit in 1 h"; exit 4; }
[ "$(cat $F/build_lean.exit)" = 0 ] || { log "stop: the L build failed"; exit 4; }
head=$(git -C $W rev-parse HEAD)
case $head in bfc3be1e*) ;; *) log "stop: ab-lean is at $head, not bfc3be1e"; exit 4;; esac
sha=$(shasum -a 256 $Z | cut -d' ' -f1)
[ "$sha" = 9e7a70a5da38f3416522a7e6a5816ae2225bb3ee30604c1ce281b95e2a9fa7e7 ] || { log "stop: the state's sha256 is $sha"; exit 4; }
log "build ok, ab-lean at $head, state sha256 $sha"

gate() {
  local r=$1 tries=0 t p
  log "gate $r: waiting for 12 min of CPU below 40% (my 6-thread run is above 70%; macOS daemons hold about 20%)"
  $WA cpu --below 40% --for 12m --timeout 3h > /dev/null 2>&1 || { log "stop: $r found no 12 min of quiet CPU in 3 h"; exit 5; }
  while true; do
    t=$(tb); p=$(pct)
    if [ -n "$t" ] && [ "$t" -ge 65000 ] && [ "$p" -ge 10 ]; then break; fi
    tries=$((tries+1))
    if [ $tries -gt 24 ]; then log "stop: $r waited 2 h more for the Thermal Budget at the cap and the battery at 10% (budget '$t', battery $p%)"; exit 5; fi
    $WA cpu --below 40% --for 2m --timeout 30m > /dev/null 2>&1
  done
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') gate: $r cool start released, battery $p%, Thermal Budget $t" >> $F/gate.log
}

cmp() {  # cmp LOG OUT1 OUT2 ...: the compare, its exit status on the log's last line
  local lg=$1; shift
  $PYL i1295/bench_step.py compare "$@" > $F/$lg 2>&1; echo "rc $?" >> $F/$lg
  log "compare $lg: $(grep -E '^(OK|FAIL)' $F/$lg | grep -v control | head -n 2 | tr '\n' ';') $(tail -n 1 $F/$lg)"
}

for spec in "L_1:$PYL:" "P_2:$PYP:" "Lf_3:$PYL:HP_COLS_FORM=fieldtilt" "Lf_4:$PYL:HP_COLS_FORM=fieldtilt" "P_5:$PYP:" "L_6:$PYL:"; do
  r=${spec%%:*}; rest=${spec#*:}; py=${rest%%:*}; ev=${rest#*:}
  gate $r
  unset HP_COLS_FORM HP_FFT_DMAT
  [ -n "$ev" ] && export "$ev"
  tstart=$(date '+%Y-%m-%d %H:%M:%S' -v-20M)
  log "start $r load $(sysctl -n vm.loadavg) battery $(pmset -g batt | tail -1 | cut -c1-80) python $py env '${ev:-none}'"
  ( while true; do
      b=$(pmset -g batt | tail -1 | tr '\t' ' ' | cut -c25-90)
      echo "$(date -u +%H:%M:%S) $(sysctl -n vm.loadavg) $b" >> $F/load_$r.log
      p=$(echo "$b" | grep -o '[0-9]*%' | head -1 | tr -d '%')
      if echo "$b" | grep -q discharging && [ -n "$p" ] && [ "$p" -le 3 ]; then
        echo "$(date -u '+%Y-%m-%d %H:%M:%S') battery guard: $b, killing $r" >> $F/run_bench.log
        pkill -f "bench_step.py step $F/$r "
      fi
      sleep 60
    done ) &
  LP=$!
  # 10 min in, 5 s of stack samples: which Taylor-sum function runs shows which column form the process took
  ( sleep 600; pid=$(pgrep -f "bench_ste[p].py step $F/$r " | while read q; do ps -o comm= -p $q | grep -q "Python$" && echo $q; done | tail -n 1); [ -n "$pid" ] && /usr/bin/sample $pid 5 -file $F/sample_$r.txt > /dev/null 2>&1 ) &
  SP=$!
  caffeinate -is /usr/bin/time -l nice -n 10 perl -e 'alarm 10800; exec @ARGV' $py i1295/bench_step.py step $F/$r $Z --threads 6 --match out --plan stored > $F/$r.log 2>&1
  rc=$?
  kill $LP $SP 2>/dev/null
  tend=$(date '+%Y-%m-%d %H:%M:%S' -v+1M)
  log "end $r rc $rc"
  echo $rc > $F/$r.exit
  /usr/bin/log show --start "$tstart" --end "$tend" --style compact --predicate 'eventMessage CONTAINS "Thermal Budget"' 2>/dev/null | gzip > $F/thermal_$r.txt.gz
  unset HP_COLS_FORM
  if [ $rc != 0 ]; then log "stop: $r failed"; exit 6; fi
  case $r in
    P_2)  cmp compare_L1_P2.log $F/L_1 $F/P_2 ;;
    Lf_3) cmp compare_L1_Lf3.log $F/L_1 $F/Lf_3
          if python3 -I -c "
import json, sys
a = json.load(open('$F/L_1.json'))['t_call']; b = json.load(open('$F/Lf_3.json'))['t_call']
print('stop bar: L_1', a, 'Lf_3', b, 'ratio', round(a / b, 4))
sys.exit(1 if a > 1.10 * b else 0)" >> $F/run_bench.log; then log "stop bar not met, going on"; else log "stop: the bar (3) is met, L_1 > 1.10 x Lf_3"; exit 7; fi ;;
    Lf_4) cmp compare_Lf.log $F/Lf_3 $F/Lf_4 ;;
    P_5)  cmp compare_P.log $F/P_2 $F/P_5
          cmp compare_P2_AB_pre1.log $F/P_2 $A/pre_1 ;;
    L_6)  cmp compare_L.log $F/L_1 $F/L_6
          cmp compare_L1_AB_post2.log $F/L_1 $A/post_2 ;;
  esac
done
log "all done"
