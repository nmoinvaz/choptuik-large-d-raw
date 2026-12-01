#!/bin/bash
# hp PR bit rows on dh370, second pass of the jets rows: the first pass ran without the reference's inputs file
# (refs/jets_inputs_inputs.npz), so M = 32's resampled input differed from the reference's (its own sha line says so).
# Runs after bits_pr_370.sh ends (its exits.txt reads `done`); output in raw/bits_pr/jets2/.
set -u
R=$HOME/Source/i1119
O=$R/raw/bits_pr/jets2
REF=$R/refs
HP=$R/hp_pr/hp
PY=$R/venv/bin/python
mkdir -p "$O"
while ! grep -q '^done' $R/raw/bits_pr/exits.txt 2>/dev/null; do sleep 30; done
cd "$HP" || exit 2
export PYTHONPATH=$R/site_pr:$R/site_md RAYON_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1
t() { date -u '+%F %H:%M:%S'; }
: > "$O/exits.txt"
run() { name=$1; shift; echo "start $name $(t)" >> "$O/exits.txt"; nice -n 10 "$@" > "$O/$name.log" 2>&1; echo "$name exit $? $(t)" >> "$O/exits.txt"; }
run highm_jets_inputs $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json
run highm_jets_inputs_kappa $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json --mutate=kappa
echo done >> "$O/exits.txt"
