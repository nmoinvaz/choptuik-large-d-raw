#!/bin/bash
# c1check at M = 5 (h = 1e-18), the M = 5 certificate's ray from raw I1158-dh370/step5-main2; old (fixed 1e-11) and new code
source ~/out1081/scripts/env.sh
RAW=$HOME/choptuik-large-d-raw
RD=$RAW/I1158-dh370/step5-main2/lemma6b1_runs_M5_cert
X5=$(jsonkey $RD/ray.json x)
run() { local d=$1 log=$2; shift 2; local t0=$(date +%s)
  ( cd $d && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py "$@" > $log 2>&1; echo "exit $?" >> $log; echo "wall $(( $(date +%s) - t0 )) s" >> $log ); }
for v in "" "--mutate=nov"; do n=${v:+_nov}
  run $NEW $OUT/logs/m5_new${n}.log c1check --M=5 --h=1e-18 --x=$X5 --runsdir=$RD $v &
  run $OLD $OUT/logs/m5_old${n}.log c1check --M=5 --h=1e-18 --x=$X5 --runsdir=$RD $v &
done
wait
