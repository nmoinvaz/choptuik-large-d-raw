#!/bin/sh
# I434-mac, after run_planted.sh: blend.py on arc2 (information), the cubic3 fit with its check and C1, C4 again on
# the final code (c4_after2), then cubic3's Z0, C2 and N14. Run from solver/independent_second_zero.
# $1: a directory holding I82-win2's sigF_*.json; $2: a directory holding I203-mac/v2's real.json.
PY=/Users/nathan/venv-314/bin/python
OUT=/Users/nathan/Source/raw-i434/I434-mac
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad
export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4 OPENBLAS_NUM_THREADS=4
wait-arriba log --existing -p '^verdict N14 cubic' --timeout 60m $OUT/exits.txt > /dev/null || exit 1
nice -n 10 $PY -I -W ignore blend.py arc2 "$1" 0,0.1,1 --out $OUT/blend_arc2.json --real "$2/real.json" > $OUT/blend_arc2.txt 2>&1
echo "blend arc2 (information) exit $? (0 = lambda 1 matches the real run)" >> $OUT/exits.txt
$OUT/run_fit.sh "$1" cubic3
mkdir -p $SP/after2 $OUT/c4_after2 && cp *.py *.json $SP/after2/
$OUT/run_c4.sh $SP/after2 $OUT/c4_after2
$OUT/c4_compare.sh c4_after2 > $OUT/C4_compare_after2.txt
echo "C4 compare, final code (c4_after2) exit $? (0 = unchanged)" >> $OUT/exits.txt
$OUT/run_planted.sh "$2" cubic3
