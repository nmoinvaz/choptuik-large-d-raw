#!/bin/bash
# t5's order m391 (hc, 2026-12-16 02:01 UTC): gamma at D 3.00965625 on mm5's 22-node walk state W40, the recipe of
# ../d3107500_m320_h22 with this state, sigma and paths, and the m381 build (choptuik-1294 at main 55e8acb2, venv-1294).
# usage: chain.sh checks   (input check, plain/stored/control checks, the stop rule)
#        chain.sh main     (the main run with the Newton gate; needs a "go" from the checks)
cd /Users/nathan/Source/choptuik-1294/hp
export PATH=/Users/nathan/Source/venv-1294/bin:$PATH
PY=/Users/nathan/Source/venv-1294/bin/python
F=/Users/nathan/Source/choptuik-large-d-raw/I1274-macm3/d30965625_m320_h22
Z=/Users/nathan/Source/scratch-1274/inputs/nh30965625h22w_D3.009656_M320.npz
SG=8.97506
TH=6
GATE=$F/newton_gate.py
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
if pgrep -f 'rii.py|fft_dmat_check' > /dev/null; then log "refused: a rii.py or fft_dmat_check is running"; exit 3; fi
case "$1" in
checks)
  sha=$(shasum -a 256 "$Z" | cut -d' ' -f1); size=$(stat -f %z "$Z")
  log "input sha256 $sha size $size"
  if [ "$sha" != d7ece7390cf62e5998165eee3dc6436bcd7f3d315d398f9a9d12d08a27c20777 ] || [ "$size" != 1016302 ]; then log "stop: input differs from t5's sha256 or size"; exit 4; fi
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
  log "chart rule: $ok" ;;
main)
  ok=$($PY -I $F/rule.py $F/checks.log)
  case "$ok" in
    go*)
      log "main run start ($ok)"
      caffeinate -is nice -n 10 /usr/bin/time -l perl -e 'alarm 108000; exec @ARGV' python i1274/rii.py $F/rii_m320_block "$Z" --tilt --storage block --plan stored --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 2 --compare --save $F/nh30965625h22w_D3.009656_M320_newton.npz > $F/rii_m320_block.log 2>&1 &
      while true; do
        sleep 60
        if ! pgrep -f "rii.py $F/rii_m320_block " > /dev/null; then break; fi
        g=$($PY -I $GATE $F/rii_m320_block.log)
        case "$g" in
          stop*) log "newton gate: $g; killing the run before the factor"; pkill -f "rii.py $F/rii_m320_block "; break ;;
        esac
      done
      wait
      log "main run ended: $($PY -I $GATE $F/rii_m320_block.log)" ;;
    *) log "chain: stop, the main run did not start ($ok)" ;;
  esac ;;
*) echo "usage: chain.sh checks|main"; exit 2 ;;
esac
