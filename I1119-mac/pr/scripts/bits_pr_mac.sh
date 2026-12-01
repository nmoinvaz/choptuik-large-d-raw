#!/bin/bash
# hp PR (wip/i1119-cuts) bit rows on the Mac, native build: highm_check.py against the stored references, then form S's
# tangents_check and cols_in_flight_check. Each command's output in OUT/<name>.log, its exit in OUT/exits.txt.
#   bits_pr_mac.sh SITE OUT
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
SITE=$1; O=$2
REF=$SP/pr/refs
HP=/Users/nathan/Source/choptuik-i1119-pr/hp
PY=$HOME/Source/venv-md21/bin/python
mkdir -p "$O"; cd "$HP" || exit 2
export PYTHONPATH=$SITE RAYON_NUM_THREADS=2
t() { date -u '+%F %H:%M:%S'; }
: > "$O/exits.txt"
run() { name=$1; shift; echo "start $name $(t)" >> "$O/exits.txt"; nice -n 10 "$@" > "$O/$name.log" 2>&1; echo "$name exit $? $(t)" >> "$O/exits.txt"; }
run highm_ref $PY -X utf8 highm_check.py ref --compare=$REF/ref_main.json --Ms=48,64,80 --threads=2
run highm_scaled $PY -X utf8 highm_check.py scaled --compare=$REF/scaled_main.json
run highm_jets_inputs $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json
run highm_jets_inputs_kappa $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json --mutate=kappa
S13=$SP/step4/state/S13.npz
run cols_in_flight_check $PY -X utf8 cols_in_flight_check.py $S13 300 4
run tangents_check_2_4parts env PARTS=2,4 $PY -X utf8 tangents_check.py $S13 120 4
run tangents_check_8parts env PARTS=8 $PY -X utf8 tangents_check.py $S13 30 4
echo done >> "$O/exits.txt"
