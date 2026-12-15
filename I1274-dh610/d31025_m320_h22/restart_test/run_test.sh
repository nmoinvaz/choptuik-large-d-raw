#!/bin/bash
source ~/Source/venv-1284/bin/activate
cd ~/Source/choptuik-1274-h22
T=~/Source/raw-1274/I1274-dh610/d31025_m320_h22/restart_test
Z=$T/job1_run_newton.npz
for n in plain control; do
  x=""; [ $n = control ] && x="--mutate=chart"
  echo "$n start $(date -u '+%F %T')" >> $T/test.log
  nice -n 10 python3 hp/i1274/rii.py $T/chk_$n $Z --tilt --check_only --sigma 0 --threads 4 --plan stored $x > $T/chk_$n.log 2>&1
  echo "$n exit $?" >> $T/test.log
  grep -E "\|F\||Error|Traceback|stores no plan|SystemExit" $T/chk_$n.log | tail -n 2 >> $T/test.log
done
echo "done $(date -u '+%F %T')" >> $T/test.log
