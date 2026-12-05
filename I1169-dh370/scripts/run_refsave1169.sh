#!/bin/bash
# The ref reference at wip/i1169-md690 (new planner), saved, then compared by a second run.
D=$HOME/Source/choptuik-large-d-raw/I1169-dh370
PY=$HOME/Source/venv-1169/bin/python
cd $HOME/Source/choptuik-1169md/hp || exit 2
export OPENBLAS_NUM_THREADS=1
s=$(date +%s); nice -n 10 $PY highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --save=$D/ref_md690/ref_md690.json > $D/ref_md690/ref_save.log 2>&1; echo "ref_save $? $(( $(date +%s) - s )) s" >> $D/ref_md690/exit_codes.txt
s=$(date +%s); nice -n 10 $PY highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --compare=$D/ref_md690/ref_md690.json > $D/ref_md690/ref_compare.log 2>&1; echo "ref_compare $? $(( $(date +%s) - s )) s" >> $D/ref_md690/exit_codes.txt
