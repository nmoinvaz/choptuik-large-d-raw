#!/bin/bash
# run_checks.sh: the checks of the branch tree after item 2, each into its own log; checks/done when all have run
T=~/Source/choptuik-1185e; D=$(dirname "$(readlink -f "$0")"); PY=~/Source/venv-1169/bin/python
cd $T || exit 2
run() { n=$1; shift; s=$(date +%s); nice -n 10 "$@" > $D/$n.log 2>&1; echo "exit $? seconds $(( $(date +%s) - s ))" >> $D/$n.log; }
run check_numbers $PY check_numbers.py
run anchors_selftest $PY solver/proof/float64_audit_anchors.py --selftest
run table_selftest $PY solver/proof/float64_audit_table.py --selftest
for m in margin exclude pool notrun transcription resolved stages inventory anchors; do
  run table_selftest_$m $PY solver/proof/float64_audit_table.py --selftest --mutate=$m
done
run la_sites $PY solver/proof/check_la_sites.py
run check_numbers_selftest $PY check_numbers.py --selftest
echo done > $D/done
