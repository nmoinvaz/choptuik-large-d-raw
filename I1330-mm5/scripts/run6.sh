#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes
S=$O/runs/s6
cd /Users/nathan/Source/choptuik-1330modes/solver/inner_conv || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') mode_field.py $*"; nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -W ignore mode_field.py "$@"; echo "exit $?"; }
run spectrum "$O/law/e25/n6.txt" --J=110 --M=35 --out="$S" --procs=3
for p in 48 96; do run walk "$O/law/e25/n6.txt" --list="$S/spectrum_J110_M35.json" --out="$S" --pieces=$p --procs=3; done
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done s6"
