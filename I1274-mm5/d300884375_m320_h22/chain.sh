#!/bin/bash
# t5's m455: the d31090625_m320_h22 run on W66r (D 3.00884375, 22 nodes), sigma from t5's quadratic fit; the chart checks and the
# plain/stored ratio rule, then the main run with --plan stored. rii.py from the worktree choptuik-1274m (main 23a065f8).
S=$HOME/Source/i1274-scratch; R=$HOME/Source/raw-1274; F=$R/I1274-mm5/d300884375_m320_h22
export HPDIR=$HOME/Source/choptuik-1274m/hp
Z=$R/I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320.npz
SG=9.11772
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
sha=$(shasum -a 256 "$Z" | cut -d' ' -f1); log "input sha256 $sha"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  bash $S/jobm3.sh $F/chk_$n.log i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --sigma 0 --threads 10 "$@"
  rc=$?
  grep -E "\|F\||Error|Traceback|stores no plan" $F/chk_$n.log | tail -n 2 >> $F/checks.log
  echo "$n exit $rc" >> $F/checks.log
}
run plain
run stored --plan stored
run control --mutate=chart --plan stored
echo "checks done $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
ok=$($HOME/Source/venv-1274/bin/python -I $F/rule.py $F/checks.log)
log "chart rule: $ok"
case "$ok" in
  go*) bash $S/jobm3.sh $F/rii_m320_block.log i1274/rii.py $F/rii_m320_block "$Z" --tilt --storage block --plan stored --sigma $SG --threads 10 --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/nh30884375h22wr_D3.008844_M320_newton.npz ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
