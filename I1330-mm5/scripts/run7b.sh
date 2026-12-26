#!/bin/sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes
S=$O/runs/s7
cd /Users/nathan/Source/choptuik-1330modes/solver/inner_conv || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') mode_field.py $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -W ignore mode_field.py "$@"; echo "exit $?"; }
run spectrum "$O/law/e25/n7.txt" --J=100 --M=33 --out="$S" --top=1.08 --procs=2
run spectrum "$O/law/e25/n7.txt" --J=110 --M=37 --out="$S" --top=1.08 --procs=2
for p in 48 96; do run walk "$O/law/e25/n7.txt" --list="$S/spectrum_J110_M37.json" --out="$S" --pieces=$p --procs=2; done
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done s7"
