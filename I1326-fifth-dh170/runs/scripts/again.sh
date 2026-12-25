#!/bin/bash
# again.sh D START.npz [THREADS] [OUTDIR]: solve D from START on START's own quotients (kf 13, kc 330, ks 500, M 32), into OUTDIR (again)
. /home/nathan/Source/out-1326s5/env.sh
cd $O
D=$1; start=$2; th=${3:-1}; out=${4:-again}; mkdir -p $out
run ladder_start.py index $out/index_guess_$D.npz $out/D$D.quot.json --states=5:$start --n=5 > $out/D$D.log 2>&1
run ladder_reduce.py $start $out/D$D.npz --D=$D --M=32 --kf=13 --tail=5 --quot=$out/D$D.quot.json --ks=500 --kc=330 --threads=$th --approach=held --show=1 >> $out/D$D.log 2>&1
echo "D $D exit $? $(date -u +%H:%M)"
