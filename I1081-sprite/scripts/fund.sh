#!/bin/bash
# requirement (a): c1check at the fundamental zero (h = 1.1e-9), old code (fixed 1e-11) and new code (main), plain and nov
source ~/out1081/scripts/env.sh
run() {  # run <dir> <log> <args...>: the log gets the output, the exit status and the wall time
  local d=$1 log=$2; shift 2
  local t0=$(date +%s)
  ( cd $d && nice -n 10 timeout 1200 $PY lemma6b1_cover_M.py "$@" > $log 2>&1; echo "exit $?" >> $log; echo "wall $(( $(date +%s) - t0 )) s" >> $log )
}
for v in "" "--mutate=nov"; do
  n=${v:+_nov}
  run $NEW $OUT/logs/fund_new${n}.log c1check --M=3 --h=1.1e-9 --tag=_cert --x=$P3 $v &
  run $OLD $OUT/logs/fund_old${n}.log c1check --M=3 --h=1.1e-9 --tag=_cert --x=$P3 $v &
done
wait
