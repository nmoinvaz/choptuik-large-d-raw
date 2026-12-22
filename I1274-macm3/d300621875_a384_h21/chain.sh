#!/bin/bash
# t5, 2026-12-22: gamma at D 3.00621875 on #1302 stage 5's M' 384 check state at W150 (21 nodes, map [1.94, 0.42]), the recipe of
# ../d300646875_a320_h21 (W142 at M' 320 on this machine): three chart checks, rule.py, a map and chart guard, then the main run.
cd /Users/nathan/Source/choptuik-1274w52/hp
PY=/Users/nathan/Source/venv-1274/bin/python
F=/Users/nathan/Source/choptuik-large-d-raw/I1274-macm3/d300621875_a384_h21
Z=/Users/nathan/Source/scratch-1274/inputs/m384s5_D3.006219_M384.npz
SHA=966138557319c3e04f35522be8650639da6c3319f0b3f79dd2f09c07ba076086
SG=9.6702
TH=6
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
if pgrep -f 'i1274/rii.py' > /dev/null; then log "refused: a rii.py is running"; exit 3; fi
sha=$(shasum -a 256 "$Z" | cut -d' ' -f1)
log "input sha256 $sha"
[ "$sha" = $SHA ] || { log "stop: input sha256 differs from $SHA"; exit 4; }
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  caffeinate -is nice -n 10 $PY -B -u i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --sigma 0 --threads $TH "$@" > $F/chk_$n.log 2>&1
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
  grep "|F|" $F/chk_$n.log | tail -n 1 | grep -Eq " M 384 map [[(]1\.94, 0\.42[])] .*chart designed" || ok="stop: $n check line lacks map [1.94, 0.42] and chart designed"
done
log "chart rule: $ok"
case "$ok" in
  go*) caffeinate -is nice -n 10 /usr/bin/time -l perl -e 'alarm 129600; exec @ARGV' $PY -B -u i1274/rii.py $F/rii_a384_block "$Z" --tilt --storage block --plan stored --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 1 --compare --save $F/d300621875_a384_h21_newton.npz > $F/run.log 2>&1
       echo "main exit $?" >> $F/probe_stop.txt ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
