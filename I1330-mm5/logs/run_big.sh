#!/bin/sh
# run_big.sh N STATE STATE2 J1 M1 J2 M2 TOP: the list at two blocks, the list of a second state at the larger, the walks from 48 and 96 pieces
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-1330modes
S=$O/runs/s$1
A=$O/big/$2
B=$O/big/$3
mkdir -p "$S/state2"
cd /Users/nathan/Source/choptuik-1330modes/solver/inner_conv || exit 2
run() { echo "== $(date -u '+%Y-%m-%d %H:%M:%S') mode_field.py $*"; /usr/bin/time -l nice -n 15 /Users/nathan/Source/venv-1326k/bin/python -B -W ignore mode_field.py "$@"; c=$?; echo "exit $c"; return $c; }
run spectrum "$A" --J=$4 --M=$5 --out="$S" --top=$8 --procs=2 || exit 1
run spectrum "$A" --J=$6 --M=$7 --out="$S" --top=$8 --procs=2 || exit 1
run spectrum "$B" --J=$6 --M=$7 --out="$S/state2" --top=$8 --procs=2
for p in 48 96; do run walk "$A" --list="$S/spectrum_J$6_M$7.json" --out="$S" --pieces=$p --procs=2; done
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') done s$1"
