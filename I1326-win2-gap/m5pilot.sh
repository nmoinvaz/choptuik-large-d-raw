#!/bin/bash
# one M = 5 tune at (A, w) = $2 with xi1 = $1
. /d/choptuik-gapcount-out/env.sh
cd $SRC
D=$OUT/m5pilot/r$1_${2/,/_}
mkdir -p $D
echo "$2" > $D/list.txt
$PY third_zero.py points --grid=$OUT/m5box2/g_grid.jsonl --list=$D/list.txt --out=$D/g_grid.jsonl --dir=$D/pts \
    --procs=1 --M=5 --rho=$1 --prec=128 --num_tol=1e-24 --num_n=18 < /dev/null
echo "== done $(date -u +%H:%M:%S)"
