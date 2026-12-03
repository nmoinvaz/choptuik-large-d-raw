#!/bin/bash
# mode_o_check.py --only agree on the D55 M48 state on the Mac, with a CPU timeline (cores per 5 s) and stack samples
# once the build has run below 1.5 cores for three samples in a row (up to three samples, a minute apart)
S=$1
STATE=$HOME/Source/choptuik-large-d-raw/I238-macm3/D55/hp_data_after/modecount_state_D55.0351_M48_kf23.npz
cd $HOME/Source/choptuik-i1157/hp
$S/venv-hp/bin/python -u mode_o_check.py $STATE $S/prof_py --kf 23 --threads 8 --only agree --allow_unraw > $S/prof_py/run.log 2>&1 &
PID=$!
secs() { ps -o time= -p $PID 2>/dev/null | awk -F'[:.]' '{ if (NF==3) print $1*60+$2+$3/100; else print $1*3600+$2*60+$3+$4/100 }'; }
prev=$(secs); t0=$(date +%s); low=0; n=0; last=0
: > $S/prof_py/timeline.txt
while kill -0 $PID 2>/dev/null; do
  sleep 5
  cur=$(secs); [ -z "$cur" ] && break
  now=$(( $(date +%s) - t0 ))
  c=$(echo "$cur $prev" | awk '{printf "%.1f", ($1-$2)/5}')
  echo "$now $c" >> $S/prof_py/timeline.txt
  prev=$cur
  if awk "BEGIN{exit !($c < 1.5)}"; then low=$((low+1)); else low=0; fi
  if [ $low -ge 3 ] && [ $n -lt 3 ] && grep -q "double-double build" $S/prof_py/run.log && [ $((now - last)) -ge 60 ]; then
    n=$((n+1)); last=$now; sample $PID 5 -file $S/prof_py/sample_$n.txt >/dev/null 2>&1
  fi
  [ $n -ge 3 ] && grep -q "octo build agree at" $S/prof_py/run.log && kill $PID && break
done
wait $PID 2>/dev/null
