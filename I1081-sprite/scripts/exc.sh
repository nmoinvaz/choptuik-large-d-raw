#!/bin/bash
# requirements (b), (c): c1check at the excited zeros' stored C^1 rays (h = 1e-11, raw I1079-macm3/h2), new code and old code
source ~/out1081/scripts/env.sh
RAW=${RAW:-$HOME/choptuik-large-d-raw}
run() {  # run <dir> <log> <args...>
  local d=$1 log=$2; shift 2
  local t0=$(date +%s)
  ( cd $d && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py "$@" > $log 2>&1; echo "exit $?" >> $log; echo "wall $(( $(date +%s) - t0 )) s" >> $log )
}
for z in 1 2; do
  RX=$RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc$z
  X=$(jsonkey $RX/ray.json x)
  A="c1check --M=3 --h=1e-11 --x=$X --runsdir=$RX"
  run $NEW $OUT/logs/exc${z}_h11_new.log          $A &
  run $NEW $OUT/logs/exc${z}_h11_new_nov.log      $A --mutate=nov &
  run $NEW $OUT/logs/exc${z}_h11_new_nov_c1tol1e-11.log $A --mutate=nov --c1tol=1e-11 &
  run $OLD $OUT/logs/exc${z}_h11_old_nov.log      $A --mutate=nov &
  wait
  run $OLD $OUT/logs/exc${z}_h11_old.log          $A &
  run $NEW $OUT/logs/exc${z}_h11_new_c1tol1e-11.log $A --c1tol=1e-11 &
  wait
done
