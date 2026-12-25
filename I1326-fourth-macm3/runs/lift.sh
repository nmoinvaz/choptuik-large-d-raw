#!/bin/sh
# lift.sh D START.npz THREADS : the 32-point state START resampled to 48 points and solved on its quotients, into lift48/
cd /Users/nathan/Source/out-1328s4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
run() { nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/"$@"; }
D=$1
run ladder_start.py index lift48/index_guess.npz lift48/D$D.quot.json --states=4:$2 --n=4 > lift48/D$D.log 2>&1
run ladder_reduce.py walk lift48 --states=$2 --D=$D --deg=0 --M=48 --kf=13 --tail=5 --quot=lift48/D$D.quot.json --ks=500 --kc=330 --threads=$3 --approach=held --show=1 >> lift48/D$D.log 2>&1
echo "D $D exit $? $(date -u +%H:%M)"
