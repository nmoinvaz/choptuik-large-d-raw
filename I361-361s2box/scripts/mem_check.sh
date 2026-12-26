#!/bin/bash
# `nk_box.py run` (X' in memory) against inverse + poly + sample (X' in files), one program, one BLAS thread: the same arrays and the same tag
set -e
OUT=C:/Users/nathan/Source/out-361s2box; NEW=C:/Users/nathan/Source/choptuik-361s2box/solver/inner_conv
PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
OPT="$(sed -n 's/^OPT="\(.*\)"$/\1/p' $OUT/bits_small_used.sh)"
A=$OUT/memA; B=$OUT/memB; mkdir -p $A $B
cp $OUT/bits/c[012].json $A/; cp $OUT/bits/c[012].json $B/
for k in 0 1 2; do $PY -B $NEW/nk_box.py inverse 0 1/20000 3 $A 20 11 $k $OPT; done
$PY -B $NEW/nk_box.py poly 0 1/20000 3 $A 20 11 $OPT
$PY -B $NEW/nk_box.py sample 0 1/20000 3 $A 20 11 3 1 $OPT > $A/sample.log
$PY -B $NEW/nk_box.py run 0 1/20000 3 $B 20 11 3 1 $OPT > $B/run.log
echo "X*.npy written by run: $(ls $B | grep -c npy$)"
$PY -B $NEW/nk_box_same.py $A/s3_1.npz $B/s3_1.npz
$PY -B -c "import numpy as np, sys; a, b = (np.load(f)['box'].tolist() for f in sys.argv[1:]); print('tags', a[-1], b[-1], 'equal' if a == b else 'DIFFER'); sys.exit(a != b)" $A/s3_1.npz $B/s3_1.npz
echo "against the unchanged program:"
$PY -B $NEW/nk_box_same.py $OUT/bits/s3_1.npz $B/s3_1.npz
