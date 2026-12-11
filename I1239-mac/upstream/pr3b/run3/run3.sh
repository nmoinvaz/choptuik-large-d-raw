#!/bin/bash
# run3 of PR 3's sel case at 256c85544: waits for run2's script to end, then three runs, each capped at 90 min.
R=/Users/nathan/Source/raw-1239s/I1239-mac/upstream/pr3b; W=/Users/nathan/Source/choptuik-wt-1239s-d3/hp; RD=/Users/nathan/Source/raw-1239s/I1239-mac/run_with_driver.py
source /Users/nathan/Source/venv-1239s/bin/activate
while pgrep -f pr3b2.sh > /dev/null; do sleep 60; done
cd $W || exit 1
for x in "sel_rust|$R/diag/sel_rust.py" "sel|newton_qd_check.py --threads=4 --cases=sel" "sel_mutate|newton_qd_check.py --threads=4 --cases=sel --mutate=state"; do
  n=${x%%|*}; a=${x#*|}
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') start $n at $(git rev-parse --short=9 HEAD): $a" >> $R/run3/run.out
  gtimeout 90m nice -n 10 python3 -u $RD python/hpkernel/driver.py $a > $R/run3/$n.log 2>&1
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') $n rc $?" >> $R/run3/run.out
done
echo "all done" >> $R/run3/run.out
