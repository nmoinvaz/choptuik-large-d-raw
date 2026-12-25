#!/bin/sh
# m48y.sh D FROM KS OUT KF TOP : m48x.sh with the free and the held harmonics given; the start is FROM/D<D>.npz
cd /Users/nathan/Source/out-1328s4 && mkdir -p $4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 RAYON_NUM_THREADS=5
nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/ladder_reduce.py walk $4 --states=$PWD/$2/D$1.npz --D=$1 --deg=0 --M=48 --kf=$5 --top=$6 --tail=5 --quot=$2/D$1.quot.json --ks=$3 --kc=330 --threads=5 --approach=held --show=1 > $4/D$1.log 2>&1
rc=$?
echo "D $1 from $2 into $4 exit $rc $(date -u +%H:%M)"
grep SOLVED $4/D$1.log
