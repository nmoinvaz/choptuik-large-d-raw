#!/bin/bash
# lift.sh D STATES THREADS OUTDIR KF [M] [DEG]: solve D on M points (48) from the state(s) STATES (comma list; DEG-degree
# extrapolation in 1/(D-2)) on the quotients of the first, with KF free harmonics, into OUTDIR
. /home/nathan/Source/out-1326s5/env.sh
cd $O; D=$1; sts=$2; out=$4; kf=$5; M=${6:-48}; deg=${7:-0}; mkdir -p $out
run ladder_start.py index $out/index_guess_$D.npz $out/D$D.quot.json --states=5:${sts%%,*} --n=5 > $out/D$D.log 2>&1
run ladder_reduce.py walk $out --states=$sts --D=$D --deg=$deg --M=$M --kf=$kf --tail=5 --quot=$out/D$D.quot.json --ks=500 --kc=330 --threads=$3 --approach=held --show=1 >> $out/D$D.log 2>&1
echo "lift D $D exit $? $(date -u +%H:%M)"
