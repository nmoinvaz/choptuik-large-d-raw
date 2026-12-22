#!/bin/bash
# The W126 recipe on #1302 stage 5's state of W150 (D 3.00621875) at M' 320, 8 threads: three chart checks, rule.py, a map and chart guard, then the main run with one Newton step
source ~/Source/venv-i1239ctl/bin/activate
cd ~/Source/i1239-ctl
F=~/Source/choptuik-large-d-raw/I1274-dh370/d300621875_a320_h21
Z=~/Source/i1274-scratch/in_W150_a320.npz
SG=9.6702
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
SHA=ae974683a0a7239288f9f2c0a899000ccdfdba65988c21323d940c231a6fb2f5; [ "$(sha256sum $Z | cut -d" " -f1)" = $SHA ] || { log "STOP: input sha256"; exit 1; }; log "input sha256 $SHA"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  nice -n 10 python3 hp/i1274/rii.py $F/chk_$n $Z --tilt --check_only --sigma 0 --threads 8 "$@" > $F/chk_$n.log 2>&1
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 2 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run stored --plan stored
run control --mutate=chart --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$(python3 -I $F/rule.py $F/checks.log)
for n in plain stored control; do
  grep "|F|" $F/chk_$n.log | tail -n 1 | grep -Eq " M 320 map [[(]1\.94, 0\.42[])] .*chart designed" || ok="stop: $n check line lacks map [1.94, 0.42] and chart designed"
done
log "chart rule: $ok"
case "$ok" in
  go*) /usr/bin/time -v nice -n 10 timeout 30h python3 hp/i1274/rii.py $F/rii_a320_block $Z --tilt --storage block --plan stored --sigma $SG --threads 8 --tol 1e-15 --max_it 16 --newton 1 --compare --save $F/d300621875_a320_h21_newton.npz > $F/run.log 2>&1
     echo "main exit $?" >> $F/probe_stop.txt ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
