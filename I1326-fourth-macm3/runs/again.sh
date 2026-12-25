#!/bin/sh
# again.sh D START.npz : solve D from START on START's own quotients (kf 13, kc 330, 1 thread), into again/
cd /Users/nathan/Source/out-1328s4
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
run() { nice -n 12 caffeinate -is /Users/nathan/Source/venv-1328s4/bin/python -u /Users/nathan/Source/choptuik-1328s4/hp/"$@"; }
D=$1; start=$2
run ladder_start.py index again/index_guess.npz again/D$D.quot.json --states=4:$start --n=4 > again/D$D.log 2>&1
run ladder_reduce.py $start again/D$D.npz --D=$D --M=32 --kf=13 --tail=5 --quot=again/D$D.quot.json --ks=500 --kc=330 --threads=1 --approach=held --show=1 >> again/D$D.log 2>&1
echo "D $D exit $? $(date -u +%H:%M)"
