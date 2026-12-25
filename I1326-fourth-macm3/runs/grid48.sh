#!/bin/sh
# grid48.sh OUTDIR DLIST THREADS [extra]: the fourth's walk on 48 points with sixth_grid.py
cd /Users/nathan/Source/out-1328s4 || exit 1
out=$1; dl=$2; th=$3; shift 3
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 caffeinate -is nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python -u \
  /Users/nathan/Source/choptuik-1328s4/hp/fourth_low_grid.py "$out" --states='seed64/D[3-4]*.npz,top63/D[0-9]*.npz' \
  --D="$dl" --threads="$th" --allow_unraw "$@"
echo "grid48 $out $dl exit $?"
