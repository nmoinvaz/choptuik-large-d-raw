#!/bin/bash
# run.sh: the pilot (check_numbers.py under the audit) at the branch head, then the checks
T=~/Source/choptuik-1185e; P=~/Source/i1185e-dh370-work/pilot10; PY=~/Source/venv-1169/bin/python
cd $T || exit 2
s=$(date +%s)
nice -n 10 $PY $T/solver/proof/float64_audit.py --json=$P/pilot_a.json --log=$P/pilot_a.log $T/check_numbers.py > $P/pilot_a.out 2>&1
echo "exit $? seconds $(( $(date +%s) - s ))" >> $P/pilot_a.out
bash ~/Source/i1185e-dh370-work/checks10/run_checks.sh
