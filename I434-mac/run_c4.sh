#!/bin/sh
# I434-mac C4: second_zero.py planted on the existing families, Kummer (seed 1, noise 1e-12) and arc (seed 1, noise 0).
# $1: a directory with second_zero.py (a copy of the code before or after the change); $2: the output directory.
PY=/Users/nathan/venv-314/bin/python
export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4 OPENBLAS_NUM_THREADS=4
cd "$1" || exit 1
nice -n 10 $PY -I -W ignore second_zero.py planted --wp 1.095 --seeds 1 --out "$2/kummer_seed1.json" > "$2/kummer_seed1_stdout.txt" 2>&1
echo "kummer exit $?" >> "$2/exits.txt"
nice -n 10 $PY -I -W ignore second_zero.py planted --family arc --wp 1.095 --noise 0 --seeds 1 --out "$2/arc_noise0_seed1.json" > "$2/arc_noise0_seed1_stdout.txt" 2>&1
echo "arc exit $?" >> "$2/exits.txt"
