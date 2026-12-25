#!/bin/sh
# top33.sh D : the 48-point state lift48/D<D>.npz solved again with p1 held to harmonic 33, quotients top33/D<D>.quot.json
cd /Users/nathan/Source/out-1328s4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/ladder_reduce.py walk top33 --states=$PWD/lift48/D$1.npz --D=$1 --deg=0 --M=48 --kf=13 --top=33 --tail=5 --quot=top33/D$1.quot.json --ks=500 --kc=330 --threads=3 --approach=held --show=1 > top33/D$1.log 2>&1
echo "D $1 top33 exit $? $(date -u +%H:%M)"
