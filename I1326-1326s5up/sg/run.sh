#!/bin/bash
# run.sh NAME STATE OUT [args]: one sixth_grid.py solve
cd /home/nathan/Source/out-1326s5up/sg
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
n=$1; s=$2; o=$3; shift 3
exec nice -n 14 /home/nathan/Source/venv-1326k/bin/python -u /home/nathan/Source/choptuik-1326s5up-s6grid/hp/sixth_grid.py $s $o --threads 1 --allow_unraw "$@" > $n.log 2>&1
