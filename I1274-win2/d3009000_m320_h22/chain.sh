#!/bin/bash
# win2 port of I1274-dh370/d3009500_m320_h22/chain.sh (t5 m465/m466): the three chart checks, rule.py, then the main run.
# Changes: venv-i1274 and the worktree C:/Users/nathan/Source/choptuik-i1274 (hp from main 1a0cce9f); state and sigma for W61;
# no nice (the launcher sets BelowNormal) and no /usr/bin/time (the launcher records cpu and memory); one BLAS thread.
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1274
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONUNBUFFERED=1
cd C:/Users/nathan/Source/choptuik-i1274
F=D:/choptuik-raw-i1070/I1274-win2/d3009000_m320_h22
Z=C:/Users/nathan/Source/i1274-win2-work/states/nh309h22w.npz
SG=9.08945
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
log "input sha256 $(sha256sum $Z | cut -d' ' -f1)"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  python hp/i1274/rii.py $F/chk_$n $Z --tilt --check_only --sigma 0 --threads 10 "$@" > $F/chk_$n.log 2>&1
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 2 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run stored --plan stored
run control --mutate=chart --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$(python -I $F/rule.py $F/checks.log)
log "chart rule: $ok"
case "$ok" in
  go*) timeout 48h python hp/i1274/rii.py $F/rii_m320_block $Z --tilt --storage block --plan stored --sigma $SG --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/rii_newton.npz > $F/rii_m320_block.log 2>&1
     echo "main exit $?" >> $F/probe_stop.txt ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
