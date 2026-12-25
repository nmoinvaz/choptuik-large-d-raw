#!/bin/sh
# m80.sh D FROM KS OUT : FROM/D<D>.npz (64 points, last node 0.8) solved in form S at --ks KS, p1 held to harmonic 33, into OUT/
cd /Users/nathan/Source/out-1328s4 && mkdir -p $4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 RAYON_NUM_THREADS=5
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/ladder_reduce.py walk $4 --states=$PWD/$2/D$1.npz --D=$1 --deg=0 --M=64 --kf=13 --top=33 --tail=5 --quot=$2/D$1.quot.json --ks=$3 --kc=330 --threads=5 --approach=held --show=1 > $4/D$1.log 2>&1
echo "D $1 ks $3 exit $? $(date -u +%H:%M)"
