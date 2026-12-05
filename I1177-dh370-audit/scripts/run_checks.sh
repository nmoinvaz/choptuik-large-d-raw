#!/bin/bash
# run_checks.sh: the gates of the rebuild at e1d9559c plus win2's README and paper diff (readme_fit216.diff), each into its own log
T=~/Source/choptuik-1177f-readme; R=~/Source/raw-pinned-1177f; D=~/Source/i1177f-dh370-work/checks; PY=~/Source/venv-1169/bin/python
cd $T || exit 2
run() { n=$1; shift; s=$(date +%s); nice -n 10 "$@" > $D/$n.log 2>&1; echo "exit $? seconds $(( $(date +%s) - s ))" >> $D/$n.log; }
run check_numbers $PY check_numbers.py
run table_selftest $PY solver/proof/float64_audit_table.py --selftest
(cd hp && run export_delta_all_verify $PY export_delta_all.py $R --verify)
run check_numbers_selftest $PY check_numbers.py --selftest
run check_numbers_full $PY check_numbers.py --full
echo done > $D/done
