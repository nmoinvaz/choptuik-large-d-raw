#!/bin/sh
# m64_30.sh D THREADS : the 48-point state lift48/D<D>.npz solved on 64 points with the same quotients, into lift64/
cd /Users/nathan/Source/out-1328s4 || exit 1
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/ladder_reduce.py walk lift64 --states=$PWD/lift48/D$1.npz --D=$1 --deg=0 --M=64 --kf=13 --tail=5 --quot=lift48/D$1.quot.json --ks=500 --kc=330 --threads=$2 --approach=held --show=1 > lift64/D$1.log 2>&1
echo "D $1 m64 exit $? $(date -u +%H:%M)"
