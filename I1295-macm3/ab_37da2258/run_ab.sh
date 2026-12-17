#!/bin/bash
# (macOS has no timeout(1): `perl -e 'alarm 10800; exec @ARGV'` is the 3 h limit)
# #1295 A/B on macm3: pre, post, post, pre; one tilted Newton step on W37 per run (t5's m409). Stops at the first failure.
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
S=$HOME/Source/scratch-1295
Z=$S/inputs/nh30975h22w_D3.009750_M320.npz
SHIM=$S/oldshim.py
cd $HOME/Source/ab-bench/hp || exit 9
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $F/run_ab.log; }
sha=$(shasum -a 256 "$Z" | cut -d' ' -f1)
if [ "$sha" != 9e7a70a5da38f3416522a7e6a5816ae2225bb3ee30604c1ce281b95e2a9fa7e7 ] || [ "$(stat -f %z "$Z")" != 1016290 ]; then log "stop: W37 npz differs"; exit 4; fi
# wait for the builds (post's exit file, or the chain's note that pre failed), then require both to have exited 0 and to import
while [ ! -f $F/build_post.exit ] && [ ! -f $F/build_chain.out ]; do sleep 30; done
if [ "$(cat $F/build_pre.exit 2>/dev/null)" != 0 ] || [ "$(cat $F/build_post.exit 2>/dev/null)" != 0 ]; then log "stop: a build failed (pre $(cat $F/build_pre.exit 2>/dev/null), post $(cat $F/build_post.exit 2>/dev/null))"; exit 7; fi
for k in pre post; do
  $HOME/Source/venv-ab-$k/bin/python -I -c "import hpkernel, multidouble; print(hpkernel.isa())" >> $F/run_ab.log 2>&1 || { log "stop: venv-ab-$k does not import"; exit 8; }
done
log "builds ok, starting the runs"
n=0
for k in pre post post pre; do
  n=$((n+1))
  r=${k}_$n
  tries=0
  while pgrep -f "rii.py|bench_step|rustc|cargo|maturin" > /dev/null; do
    tries=$((tries+1))
    if [ $tries -gt 120 ]; then log "stop: another job still running before $r"; exit 5; fi
    sleep 30
  done
  log "start $r load $(sysctl -n vm.loadavg) battery $(pmset -g batt | tail -1 | cut -c1-80)"
  ( while true; do
      b=$(pmset -g batt | tail -1 | tr '\t' ' ' | cut -c25-90)
      echo "$(date -u +%H:%M:%S) $(sysctl -n vm.loadavg) $b" >> $F/load_$r.log
      pct=$(echo "$b" | grep -o '[0-9]*%' | head -1 | tr -d '%')
      if echo "$b" | grep -q discharging && [ -n "$pct" ] && [ "$pct" -le 3 ]; then
        echo "$(date -u '+%Y-%m-%d %H:%M:%S') battery guard: $b, killing $r" >> $F/run_ab.log
        pkill -f "bench_step.py step"
      fi
      sleep 60
    done ) &
  LP=$!
  caffeinate -is /usr/bin/time -l nice -n 10 perl -e 'alarm 10800; exec @ARGV' $HOME/Source/venv-ab-$k/bin/python $SHIM i1295/bench_step.py step $F/$r $Z --threads 6 --match out --plan stored > $F/$r.log 2>&1
  rc=$?
  kill $LP
  log "end $r rc $rc"
  echo $rc > $F/$r.exit
  if [ $rc != 0 ]; then log "stop: $r failed"; exit 6; fi
done
cd $HOME/Source/ab-bench/hp
PY=$HOME/Source/venv-ab-post/bin/python
$PY i1295/bench_step.py compare $F/pre_1 $F/pre_4 > $F/compare_pre.log 2>&1; echo "rc $?" >> $F/compare_pre.log
$PY i1295/bench_step.py compare $F/post_2 $F/post_3 > $F/compare_post.log 2>&1; echo "rc $?" >> $F/compare_post.log
$PY i1295/bench_step.py compare $F/pre_1 $F/post_2 > $F/compare_pre_post.log 2>&1; echo "rc $?" >> $F/compare_pre_post.log
log "all done"
