#!/bin/sh
# own.sh D... : re-solve walk32/D<D>.npz on its own quotients, into own32/
cd /Users/nathan/Source/out-1328s4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
run() { nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/"$@"; }
for D in "$@"; do
  run ladder_start.py index own32/index_guess.npz own32/D$D.quot.json --states=4:$PWD/walk32/D$D.npz --n=4 > own32/D$D.log 2>&1
  run ladder_reduce.py walk32/D$D.npz own32/D$D.npz --D=$D --M=32 --kf=13 --tail=5 --quot=own32/D$D.quot.json --ks=500 --kc=330 --threads=4 --approach=held --show=1 >> own32/D$D.log 2>&1
  echo "D $D exit $? $(date -u +%H:%M)"
done
