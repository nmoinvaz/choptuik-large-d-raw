#!/bin/bash
# t5's order m476 (hc, 2026-12-17): gamma at D 3.00928125 on mm5's 22-node walk state W52, M 320, the recipe of
# ../d30965625_m320_h22 (W40) with these stop rules: a factor whose largest pivot is above 1e6 stops the run (pivot_gate.py);
# the Newton gate is max abs F at most 1e-26 after step 2 (newton_gate.py, cmp-identical to W40's newton_gate_final.py);
# a Newton step that cuts max abs F by less than 10x with max|dz| at most 1e-12 is the floor and the run moves on
# (the state after step 1 is copied to step1_state.npz so that dz_steps.py can read max|dz| of each step).
# usage: chain.sh checks   (input check, plain/stored/control checks, the chart rule)
#        chain.sh main     (the main run with the gates; needs a "go" from the checks)
# Code: main b148eb55 in the worktree choptuik-1274w52 (rii.py, mode_matched.py, i1274/tilt_det.py, raw_out.py, tau_map.py are
# unchanged from 8259d1c4); kernel: venv-1274, hpkernel built from choptuik-1274 at 8259d1c4 (2026-12-12 00:57).
cd /Users/nathan/Source/choptuik-1274w52/hp
PY=/Users/nathan/Source/venv-1274/bin/python
export PATH=/Users/nathan/Source/venv-1274/bin:$PATH
F=/Users/nathan/Source/choptuik-large-d-raw/I1274-macm3/d300928125_m320_h22
Z=/Users/nathan/Source/scratch-1274/inputs/nh30928125h22w_D3.009281_M320.npz
SAVE=$F/nh30928125h22w_D3.009281_M320_newton.npz
LOG=$F/rii_m320_block.log
SHA=bb4e88c7a6c5aa37350005b167db16ce1874ef40eb2afd83f101d8a39a74c19b
SIZE=1016306
SG=9.03959
TH=6
log() { echo "$(date -u '+%H:%M:%S') $*" >> $F/probe_stop.txt; }
if pgrep -f 'rii.py|fft_dmat_check' > /dev/null; then log "refused: a rii.py or fft_dmat_check is running"; exit 3; fi
case "$1" in
checks)
  sha=$(shasum -a 256 "$Z" | cut -d' ' -f1); size=$(stat -f %z "$Z")
  log "input sha256 $sha size $size"
  if [ "$sha" != $SHA ] || [ "$size" != $SIZE ]; then log "stop: input differs from t5's sha256 or size"; exit 4; fi
  run() { # name, extra flags
    n=$1; shift
    echo "$n start $(date -u '+%Y-%m-%d %H:%M')" >> $F/checks.log
    caffeinate -is nice -n 10 /usr/bin/time -l $PY i1274/rii.py $F/chk_$n "$Z" --tilt --check_only --match valley --sigma 0 --threads $TH "$@" > $F/chk_$n.log 2>&1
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
      sha=$(shasum -a 256 "$Z" | cut -d' ' -f1)
      if [ "$sha" != $SHA ]; then log "stop: input sha256 changed ($sha)"; exit 4; fi
      log "main run start ($ok)"
      caffeinate -is nice -n 10 /usr/bin/time -l perl -e 'alarm 172800; exec @ARGV' $PY i1274/rii.py $F/rii_m320_block "$Z" --tilt --storage block --plan stored --match valley --sigma $SG --threads $TH --tol 1e-15 --max_it 16 --newton 2 --compare --save $SAVE > $LOG 2>&1 &
      RUN=$!
      ( sleep 20; exec bash $F/sampler.sh ) > /dev/null 2>&1 &
      copied=0
      while true; do
        sleep 60
        if ! pgrep -f "rii.py $F/rii_m320_block " > /dev/null; then break; fi
        if [ $copied = 0 ] && grep -q 'newton 1:' $LOG; then
          sleep 20
          cp $SAVE $F/step1_state.npz
          log "step 1 state copied: sha256 $(shasum -a 256 $F/step1_state.npz | cut -d' ' -f1)"
          copied=1
        fi
        g=$($PY -I $F/newton_gate.py $LOG)
        case "$g" in
          stop*) log "newton gate: $g; killing the run before the factor"; pkill -f "rii.py $F/rii_m320_block "; break ;;
        esac
        p=$($PY -I $F/pivot_gate.py $LOG)
        case "$p" in
          stop*) log "pivot gate: $p; killing the run before its iterations"; pkill -f "rii.py $F/rii_m320_block "; break ;;
        esac
      done
      wait $RUN
      rc=$?
      log "main run ended rc $rc: $($PY -I $F/newton_gate.py $LOG); $($PY -I $F/pivot_gate.py $LOG)" ;;
    *) log "chain: stop, the main run did not start ($ok)" ;;
  esac ;;
*) echo "usage: chain.sh checks|main"; exit 2 ;;
esac
