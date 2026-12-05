#!/bin/bash
# run_checks.sh: the gates of the #1177 rebuild at the branch head, each into its own log; checks/done when all have run
T=~/Source/choptuik-1177r; R=~/Source/raw-pinned-1177r; D=$(dirname "$(readlink -f "$0")"); PY=~/Source/venv-1169/bin/python
cd $T || exit 2
run() { n=$1; shift; s=$(date +%s); nice -n 10 "$@" > $D/$n.log 2>&1; echo "exit $? seconds $(( $(date +%s) - s ))" >> $D/$n.log; }
run check_numbers $PY check_numbers.py
run anchors_selftest $PY solver/proof/float64_audit_anchors.py --selftest
run table_selftest $PY solver/proof/float64_audit_table.py --selftest
for m in margin exclude pool notrun transcription resolved stages inventory anchors; do
  run table_selftest_$m $PY solver/proof/float64_audit_table.py --selftest --mutate=$m
done
run la_sites $PY solver/proof/check_la_sites.py
cd hp
run err_classes_check $PY err_classes.py check
run err_classes_selftest $PY err_classes.py selftest
run err_classes_controls $PY err_classes.py controls
run export_delta_all_verify $PY export_delta_all.py $R --verify
cd ..
run check_numbers_selftest $PY check_numbers.py --selftest
run check_numbers_full $PY check_numbers.py --full
echo done > $D/done
