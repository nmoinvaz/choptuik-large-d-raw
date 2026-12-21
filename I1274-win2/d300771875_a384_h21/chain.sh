#!/bin/bash
# t5, 2026-12-21: gamma at D 3.00771875 on #1302's re-noded W102 at M' 384 (21 nodes, map [1.94, 0.42]), the third
# grid size after M' 256 (macm3) and 320 (this machine). Recipe: ../d3009000_m320_h22/chain.sh (W61 on win2) with dh370's W56 M' 256 map and chart guard.
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONUNBUFFERED=1
cd C:/Users/nathan/Source/choptuik-i1274
F=D:/choptuik-raw-i1070/I1274-win2/d300771875_a384_h21
Z=C:/Users/nathan/Source/i1274-win2-work/states/m384s4_a384.npz
SHA=267e0d3f8c5dfff14aa3c97922da19f5e12e8458f14813085281b67f9cdb8270
SG=9.3352
TH=16
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
sha=$(sha256sum < "$Z" | cut -d' ' -f1)
log "input sha256 $sha"
[ "$sha" = $SHA ] || { log "stop: input sha256 differs from $SHA"; exit 4; }
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  python hp/i1274/rii.py $F/chk_$n $Z --tilt --check_only --sigma 0 --threads $TH "$@" > $F/chk_$n.log 2>&1
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 2 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run stored --plan stored
run control --mutate=chart --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$(python -I $F/rule.py $F/checks.log)
for n in plain stored control; do
  grep "|F|" $F/chk_$n.log | tail -n 1 | grep -Eq " M 384 map [[(]1\.94, 0\.42[])] .*chart designed" || ok="stop: $n check line lacks map [1.94, 0.42] and chart designed"
done
log "chart rule: $ok"
case "$ok" in
  go*) start=$(date +%s)
       timeout 36h python hp/i1274/rii.py $F/rii_a384_block $Z --tilt --storage block --plan stored --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/d300771875_a384_h21_newton.npz > $F/run.log 2>&1
       echo "main exit $? after $(( $(date +%s) - start )) s" >> $F/probe_stop.txt ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
