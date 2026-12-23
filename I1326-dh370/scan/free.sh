#!/bin/bash
# free.sh M D DEG THREADS STATE[,STATE...]: all free (kfreeze none) jump at D from the fit of the states in 1/(D-2), into scan/full/free/M<M>_D<D>
M=$1; D=$2; DEG=$3; TH=$4; S=$5
R=~/Source/rawpush.1326d/I1326-dh370/scan/full; V=/home/nathan/Source/venv-1326m/bin/python; O=$R/free/M${M}_D$D; mkdir -p $O
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $V -u ~/Source/choptuik-1326h/hp/form_s.py jump $O --D $D --states_s $S --deg $DEG --held 0 --kfreeze none --mob 1 --ks 200 --kc 330 --delta fit --jac dd --res qd --own 1 --tol 1e-26 --it_max 14 --threads $TH --disc 1 --ham 0 > ~/Source/out-1326d/logs/free_M${M}_D$D.log 2>&1
echo "free M $M D $D deg $DEG rc $?" >> ~/Source/out-1326d/logs/lift_all.log
