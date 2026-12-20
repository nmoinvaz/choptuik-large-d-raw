#!/bin/bash
# t5's order m493 of 20 Dec: the d300915625_a320_h22 chain on W56's stretched-grid state at M' 320 (#1302 stage 2 A320, D 3.00915625), 4 threads, venv-m937; chart checks (stop rule), then the main run
F=$HOME/Source/choptuik-large-d-raw/I1274-dh170/d300915625_a320_h22
Z=$HOME/Source/i1274-scratch/in_W56_a320.npz
PY=$HOME/Source/venv-m937/bin/python
SG=9.06181
TH=4
cd $HOME/Source/choptuik-m937/hp
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
sha=$(sha256sum "$Z" | cut -d' ' -f1); log "input sha256 $sha"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  nice -n 10 $PY i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --sigma 0 --threads $TH "$@" > $F/chk_$n.log 2>&1
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 2 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run stored --plan stored
run control --mutate=chart --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$($PY -I $F/rule.py $F/checks.log)
log "chart rule: $ok"
case "$ok" in
  go*) /usr/bin/time -v timeout 48h nice -n 10 $PY i1274/rii.py $F/rii_a320_block "$Z" --tilt --storage block --plan stored --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/d300915625_a320_h22_newton.npz > $F/rii_a320_block.log 2> $F/rii_a320_block.time
     log "main run exit $?" ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
