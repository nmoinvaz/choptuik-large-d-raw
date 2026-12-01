#!/bin/bash
# hp PR bit rows on dh370, third pass: the whole cols_in_flight_check again (2, 4 and 8 parts, every C, controls).
# The first pass (bits_pr_370.sh) was stopped by hand after its first 8-part line so that the tangents and jets rows
# could end first (8-part rows take ~25 min each at dh370's load). Runs after bits_pr_370_jets.sh (jets2/exits.txt
# reads `done`); output in raw/bits_pr/cols2/.
set -u
R=$HOME/Source/i1119
O=$R/raw/bits_pr/cols2
HP=$R/hp_pr/hp
PY=$R/venv/bin/python
mkdir -p "$O"
while ! grep -q '^done' $R/raw/bits_pr/jets2/exits.txt 2>/dev/null; do sleep 30; done
cd "$HP" || exit 2
export PYTHONPATH=$R/site_pr:$R/site_md RAYON_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1
t() { date -u '+%F %H:%M:%S'; }
: > "$O/exits.txt"
echo "start cols_in_flight_check $(t)" >> "$O/exits.txt"
nice -n 10 $PY -X utf8 cols_in_flight_check.py $R/state/S13.npz 300 4 > "$O/cols_in_flight_check.log" 2>&1
echo "cols_in_flight_check exit $? $(t)" >> "$O/exits.txt"
echo done >> "$O/exits.txt"
