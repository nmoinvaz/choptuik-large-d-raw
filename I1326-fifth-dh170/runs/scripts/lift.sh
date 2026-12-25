#!/bin/bash
# lift.sh D START.npz THREADS [OUTDIR]: the 32-point state START resampled to 48 points and solved on its quotients, into OUTDIR (lift48)
. /home/nathan/Source/out-1326s5/env.sh
cd $O; D=$1; out=${4:-lift48}; mkdir -p $out
run ladder_start.py index $out/index_guess_$D.npz $out/D$D.quot.json --states=5:$2 --n=5 > $out/D$D.log 2>&1
run ladder_reduce.py walk $out --states=$2 --D=$D --deg=0 --M=48 --kf=13 --tail=5 --quot=$out/D$D.quot.json --ks=500 --kc=330 --threads=$3 --approach=held --show=1 >> $out/D$D.log 2>&1
echo "lift D $D exit $? $(date -u +%H:%M)"
