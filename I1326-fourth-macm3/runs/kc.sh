#!/bin/sh
# kc.sh D START.npz KC KS : START solved again on its own quotients with the series from the center KC and from the horizon KS
cd /Users/nathan/Source/out-1328s4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
run() { nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/"$@"; }
D=$1; o=kc/kc${3}_ks$4
mkdir -p $o
run ladder_start.py index $o/index_guess.npz $o/D$D.quot.json --states=4:$2 --n=4 > $o/D$D.log 2>&1
run ladder_reduce.py walk $o --states=$2 --D=$D --deg=0 --M=32 --kf=13 --tail=5 --quot=$o/D$D.quot.json --ks=$4 --kc=$3 --threads=1 --approach=held --show=1 >> $o/D$D.log 2>&1
echo "D $D kc $3 ks $4 exit $? $(date -u +%H:%M)"
