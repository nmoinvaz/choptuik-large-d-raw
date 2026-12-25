#!/bin/sh
# m64b.sh D FROM : the 48-point state FROM/D<D>.npz solved on 64 points (form S), p1 held to harmonic 33, into lift64b/
cd /Users/nathan/Source/out-1328s4 && mkdir -p lift64b
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/ladder_reduce.py walk lift64b --states=$PWD/$2/D$1.npz --D=$1 --deg=0 --M=64 --kf=13 --top=33 --tail=5 --quot=$2/D$1.quot.json --ks=500 --kc=330 --threads=5 --approach=held --show=1 > lift64b/D$1.log 2>&1
echo "D $1 64 exit $? $(date -u +%H:%M)"
