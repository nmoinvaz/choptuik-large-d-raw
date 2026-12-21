#!/bin/bash
# t5's order m508 of 21 Dec: the d300734375_a320_h21 chain on W114's stretched-grid state at M' 320 (#1302 stage 4 walk w114s4, D 3.00734375, 21 nodes), 4 threads, venv-m937, nice 10; chart checks (stop rule), a map and chart guard, then the main run
F=$HOME/Source/choptuik-large-d-raw/I1274-dh170/d300734375_a320_h21
Z=$HOME/Source/i1274-scratch/in_W114_a320.npz
PY=$HOME/Source/venv-m937/bin/python
SG=9.413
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
for n in plain stored control; do
  grep "|F|" $F/chk_$n.log | tail -n 1 | grep -Eq " M 320 map [[(]1\.94, 0\.42[])] .*chart designed" || ok="stop: $n check line lacks M 320, map [1.94, 0.42] and chart designed"
done
log "chart rule: $ok"
case "$ok" in
  go*) /usr/bin/time -v timeout 36h nice -n 10 $PY i1274/rii.py $F/rii_a320_block "$Z" --tilt --storage block --plan stored --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/d300734375_a320_h21_newton.npz > $F/rii_a320_block.log 2> $F/rii_a320_block.time
     log "main run exit $?" ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
