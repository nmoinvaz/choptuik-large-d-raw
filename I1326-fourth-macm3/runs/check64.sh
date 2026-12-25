#!/bin/sh
# check64.sh D FROM THREADS [OUT KC M] : FROM/D<D>.npz (48 points) solved again on 64 points (p1 to 63, last node 0.8), into OUT/
cd /Users/nathan/Source/out-1328s4 || exit 1
D=$1; from=$2; th=$3; out=${4:-top63}; kc=${5:-330}; M=${6:-64}
export PYTHONPATH=/Users/nathan/Source/choptuik-1328s4/hp:/Users/nathan/Source/choptuik-1328s4/solver/proof OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 RAYON_NUM_THREADS=$th
P=/Users/nathan/Source/venv-1328s4/bin/python; W=/Users/nathan/Source/choptuik-1328s4/hp
mkdir -p $out
top=$((M - 1))
$P -u $W/ladder_start.py index $out/index_guess.npz $out/D$D.quot.json --states=4:$PWD/$from/D$D.npz --n=4 > $out/D$D.log 2>&1 || exit 1
$P -c "import sys; sys.path.insert(0, '$W'); from fourth_low_walk import extend; extend('$out/D$D.quot.json', $top)" || exit 1
t0=$(date +%s)
nice -n 12 caffeinate -is $P -u $W/ladder_reduce.py walk $out --states=$PWD/$from/D$D.npz --D=$D --deg=0 --M=$M --kf=13 --top=$top --tail=5 --quot=$out/D$D.quot.json --ks=500 --kc=$kc --threads=$th --approach=held --show=1 >> $out/D$D.log 2>&1
rc=$?
echo "check D $D M $M kc $kc into $out exit $rc, $(( $(date +%s) - t0 )) s, $(date -u +%H:%M)"
grep SOLVED $out/D$D.log
