#!/bin/bash
# rsolve.sh TAG D M START FROM_K NEW_K RK THREADS [--mutate]: ratio_start then deg 0 jump at kfreeze NEW_K, kc 600, into lift/TAG
TAG=$1; D=$2; S=$4; FK=$5; NK=$6; RK=$7; TH=$8; MU=$9  # MU: extra ratio_start flags, e.g. --ref=A,B
R=~/Source/rawpush.1326d/I1326-dh370/scan/full; O=$R/lift/$TAG; mkdir -p $O
~/Source/venv-1326m/bin/python ~/Source/out-1326d/ratio_start.py $S $O/start.npz $FK $NK $RK $MU > ~/Source/out-1326d/logs/rstart_$TAG.log 2>&1 || { echo "$TAG FAILED rstart" >> ~/Source/out-1326d/logs/lift_all.log; exit 1; }
KC=${KC:-600} ~/Source/out-1326d/solve.sh $TAG $D $O/start.npz 1 200 ${KFZ:-$NK} dd qd 1e-26 $TH
