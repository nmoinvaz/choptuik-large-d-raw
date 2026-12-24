#!/bin/bash
# relay800.sh: the six states 7.125..6.875 with an added node 0.8 and ks 400, re-solved at their own D (one thread each)
R=~/Source/rawpush.1326d/I1326-dh370/scan/full/lift
D=$1; S=$2; O=$R/rl800_M64_D$D; mkdir -p $O
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 nice -n 10 ~/Source/venv-1326m/bin/python -u ~/Source/choptuik-1326h/hp/form_s.py relayout $S $O --add 0.8 --ks 400 --solve 1 --threads 1 > ~/Source/out-1326d/logs/relay800_D$D.log 2>&1
echo "rl800_M64_D$D rc $?" >> ~/Source/out-1326d/logs/lift_all.log
