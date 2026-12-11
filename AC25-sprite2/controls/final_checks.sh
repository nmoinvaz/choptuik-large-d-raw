#!/bin/bash
# re-runs the cheap checks whose results the report quotes, with their exit codes
cd ~/wac25 && source ~/venv/bin/activate
O=~/outac25
run() { echo; echo "\$ $*"; "$@"; echo "exit $?"; }
run python $O/acc/compare_pilot.py
run python $O/acc/compare_orig.py
run python solver/harmony/magnetism/wavemap_scan.py compare $O/run60/all60.jsonl $O/run80/all80.jsonl --thresh=1e-50
run python $O/controls/summarize.py
run python solver/harmony/magnetism/wavemap_scan.py published $O/run80/all80.jsonl
echo; echo "# controls that must fail (exit 1 expected)"
run python solver/harmony/magnetism/wavemap_scan.py published $O/scan30/mutated_d4.jsonl
run python solver/harmony/magnetism/wavemap_scan.py compare $O/controls/shortN_80_150_d4.5.jsonl $O/controls/ref80_d4.5.jsonl --thresh=1e-50
