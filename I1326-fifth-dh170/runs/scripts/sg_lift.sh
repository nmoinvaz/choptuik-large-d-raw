#!/bin/bash
# sg_lift.sh D OUTDIR THREADS KF STATES: guess at D from the 32-point states (resampled to 48), solved by sixth_grid.py
. /home/nathan/Source/out-1326s5/env.sh
D=$1; out=$2; mkdir -p $out; cd $out
run sixth_walk.py --guess $D $out/D${D}_guess.npz --states "$5" --M 48 --deg 4 > D$D.log 2>&1
run sixth_grid.py $out/D${D}_guess.npz $out/D$D.npz --M 48 --kf $4 --threads $3 --ks 500 --allow_unraw >> D$D.log 2>&1
echo "sg_lift D $D exit $? $(date -u +%H:%M)"
