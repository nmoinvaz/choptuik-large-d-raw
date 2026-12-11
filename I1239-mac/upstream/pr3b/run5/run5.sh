#!/bin/bash
# run5 of PR 3's sel case at cbc8bd456: the check and its control, verbose, each capped at 2 h.
R=/Users/nathan/Source/raw-1239s/I1239-mac/upstream/pr3b; W=/Users/nathan/Source/choptuik-wt-1239s-d3/hp; RD=/Users/nathan/Source/raw-1239s/I1239-mac/run_with_driver.py
source /Users/nathan/Source/venv-1239s/bin/activate
cd $W || exit 1
for x in "sel|newton_qd_check.py --threads=4 --cases=sel --verbose" "sel_mutate|newton_qd_check.py --threads=4 --cases=sel --mutate=state --verbose"; do
  n=${x%%|*}; a=${x#*|}
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') start $n at $(git rev-parse --short=9 HEAD): $a" >> $R/run5/run.out
  gtimeout 2h nice -n 10 python3 -u $RD python/hpkernel/driver.py $a > $R/run5/$n.log 2>&1
  rc=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') $n rc $rc" >> $R/run5/run.out
done
echo "all done" >> $R/run5/run.out
