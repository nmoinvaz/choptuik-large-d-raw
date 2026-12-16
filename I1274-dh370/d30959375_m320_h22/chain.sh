#!/bin/bash
# t5's order of 2026-12-16 (m398): the d30990625_m320_h22 recipe at D 3.00959375 (state W42) on venv-55e8acb2: three chart checks, rule.py, then the main run
source ~/Source/venv-55e8acb2/bin/activate
cd ~/Source/choptuik-55e8
F=~/Source/choptuik-large-d-raw/I1274-dh370/d30959375_m320_h22
Z=~/Source/i1274-dh370-work/states/nh30959375h22w.npz
SG=8.98567
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
log "input sha256 $(sha256sum $Z | cut -d' ' -f1)"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  nice -n 10 python3 hp/i1274/rii.py $F/chk_$n $Z --tilt --check_only --sigma 0 --threads 10 "$@" > $F/chk_$n.log 2>&1
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 2 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run stored --plan stored
run control --mutate=chart --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$(python3 -I $F/rule.py $F/checks.log)
log "chart rule: $ok"
case "$ok" in
  go*) /usr/bin/time -v nice -n 10 timeout 48h python3 hp/i1274/rii.py $F/run $Z --tilt --storage block --plan stored --sigma $SG --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/run_newton.npz > $F/run.log 2>&1
     echo "main exit $?" >> $F/probe_stop.txt ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
