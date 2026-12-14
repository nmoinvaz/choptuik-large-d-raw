#!/bin/bash
# t5's order (hc, 2026-12-14 about 14:15 UTC): gamma at D 3.01084375 on mm5's 22-node walk state W2, the recipe of
# I1274-mm5/d31090625_m320_h22: chart checks (plain, stored, control), the stop rule, then the main run with --plan stored
cd /Users/nathan/Source/choptuik-1274/hp
export PATH=/Users/nathan/Source/venv-1274/bin:$PATH
PY=/Users/nathan/Source/venv-1274/bin/python
F=/Users/nathan/Source/choptuik-large-d-raw/I1274-macm3/d31084375_m320_h22
Z=/Users/nathan/Source/scratch-1274/inputs/nh31084375h22w_D3.010844_M320.npz
SG=8.7838
TH=6
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
sha=$(shasum -a 256 "$Z" | cut -d' ' -f1); log "input sha256 $sha"
run() { # name, extra flags
  n=$1; shift
  echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
  caffeinate -is nice -n 10 /usr/bin/time -l python i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --sigma 0 --threads $TH "$@" > $F/chk_$n.log 2>&1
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
  go*)
    log "main run start"
    caffeinate -is nice -n 10 /usr/bin/time -l perl -e 'alarm 172800; exec @ARGV' python i1274/rii.py $F/rii_m320_block "$Z" --tilt --storage block --plan stored --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/nh31084375h22w_D3.010844_M320_newton.npz > $F/rii_m320_block.log 2>&1 &
    while true; do
      sleep 60
      if ! pgrep -f "rii.py $F/rii_m320_block " > /dev/null; then break; fi
      g=$($PY -I $F/newton_gate.py $F/rii_m320_block.log)
      case "$g" in
        stop*) log "newton gate: $g; killing the run before the factor"; pkill -f "rii.py $F/rii_m320_block "; break ;;
      esac
    done
    wait
    log "main run ended: $($PY -I $F/newton_gate.py $F/rii_m320_block.log)" ;;
  *) log "chain: stop, the main run did not start ($ok)" ;;
esac
