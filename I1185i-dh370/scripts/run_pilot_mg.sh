#!/bin/bash
# run_pilot.sh PILOTDIR: check_numbers.py under the audit at the branch head, the items the table's rows are read from
T=~/Source/choptuik-1185p-mg; P=$1; PY=~/Source/venv-1169/bin/python
cd $T || exit 2
s=$(date +%s)
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $PY $T/solver/proof/float64_audit.py --json=$P/pilot_a.json --log=$P/pilot_a.log $T/check_numbers.py > $P/pilot_a.out 2>&1
echo "exit $? seconds $(( $(date +%s) - s ))" >> $P/pilot_a.out
echo done > $P/done
