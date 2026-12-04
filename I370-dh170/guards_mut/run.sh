#!/bin/bash
# Controls for the resolution: lemma6_jump_M.py with (A) the #1155-form block (no refusal of a B without lohner_order) and
# (B) the LOHNER_ORDER mismatch refusal removed. fixed_point_guards.sh guard 4 must report UNEXPECTED for each, and exit 1.
SP=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/i370
O=$HOME/Source/raw-i1162/I370-dh170/guards_mut
W=$HOME/Source/choptuik-370mut/solver/proof
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
cd $W || exit 1
cp lemma6_jump_M.py $SP/orig.py
for m in A B; do
  cp $SP/mut$m.py lemma6_jump_M.py
  PY=$PY RAW=$HOME/Source/raw-i1162 ONLY='^4 ' OPENBLAS_NUM_THREADS=1 nice -n 10 bash fixed_point_guards.sh > $O/mut$m.log 2>&1; echo $? > $O/mut$m.rc
done
cp $SP/orig.py lemma6_jump_M.py
echo done > $O/done
