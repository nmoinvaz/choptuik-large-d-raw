#!/bin/bash
# hp PR (wip/i1119-cuts) bit rows on dh370, native build (site_pr: 5.3.0, -C target-cpu=native, AVX2): the Mac's rows
# (bits_pr_mac.sh), one at a time, nice 10. Each command's output in OUT/<name>.log, its exit in OUT/exits.txt.
# Waits for the D 50000 row (raw/d50k/DONE) and for 12 GB of available memory first.
set -u
R=$HOME/Source/i1119
O=$R/raw/bits_pr
REF=$R/refs
HP=$R/hp_pr/hp
PY=$R/venv/bin/python
mkdir -p "$O"
while [ ! -e $R/raw/d50k/DONE ]; do sleep 30; done
avail() { awk '/^MemAvailable/{print int($2/1048576)}' /proc/meminfo; }
while [ "$(avail)" -lt 12 ]; do sleep 60; done
cd "$HP" || exit 2
export PYTHONPATH=$R/site_pr:$R/site_md RAYON_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1
t() { date -u '+%F %H:%M:%S'; }
: > "$O/exits.txt"
run() { name=$1; shift; echo "start $name $(t)" >> "$O/exits.txt"; nice -n 10 "$@" > "$O/$name.log" 2>&1; echo "$name exit $? $(t)" >> "$O/exits.txt"; }
run highm_ref $PY -X utf8 highm_check.py ref --compare=$REF/ref_main.json --Ms=48,64,80 --threads=2
run highm_scaled $PY -X utf8 highm_check.py scaled --compare=$REF/scaled_main.json
run highm_jets_inputs $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json
run highm_jets_inputs_kappa $PY -X utf8 highm_check.py jets --compare=$REF/jets_inputs.json --mutate=kappa
S13=$R/state/S13.npz
run cols_in_flight_check $PY -X utf8 cols_in_flight_check.py $S13 300 4
run tangents_check_2_4parts env PARTS=2,4 $PY -X utf8 tangents_check.py $S13 120 4
run tangents_check_8parts env PARTS=8 $PY -X utf8 tangents_check.py $S13 30 4
echo done >> "$O/exits.txt"
