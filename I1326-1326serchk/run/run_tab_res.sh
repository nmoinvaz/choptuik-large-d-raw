#!/bin/sh
O=/Users/nathan/Source/out-1326serchk
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326serchk/solver/inner_conv || exit 1
S="$O/lad/n1_M17.txt"
for n in 6 7 8 9 10 11; do for f in M17 M21 M25 M29 M33; do S="$S $O/lad/n${n}_$f.txt"; done; done
nice -n 12 /Users/nathan/Source/venv-1274/bin/python series_state_check.py table --what=residual --csv=data/series_state_residual.csv --states $S
