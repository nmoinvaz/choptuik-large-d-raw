#!/bin/bash
# Independent shooting check: f0 planted, f1 against the interval, and the mutated middle equation (must fail)
S=<mac>
PY=$HOME/Source/venv-md720/bin/python
run() { local name=$1 want=$2; shift 2; local t0=$(date +%s); timeout 1500 nice -n 10 "$@" > $S/$name.log 2>&1; local rc=$?
  local ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s) - t0 )) s" >> $S/indep_summary.txt; }
: > $S/indep_summary.txt
run indep_f0 0 $PY $S/indep_f1.py --profile f0
run indep_f1 0 $PY $S/indep_f1.py
run indep_f1_mutmid 1 $PY $S/indep_f1.py --mutate=mid
echo "done $(date -u +%H:%M)" >> $S/indep_summary.txt
