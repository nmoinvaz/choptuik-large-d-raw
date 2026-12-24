#!/bin/bash
# solve.sh TAG D STATE MOB KS KF JAC RES TOL THREADS: deg 0 re-solve of a state (same M) at kfreeze KF into scan/full/lift/TAG
TAG=$1; D=$2; S=$3; MOB=$4; KS=$5; KF=$6; JAC=${7:-dd}; RES=${8:-qd}; TOL=${9:-1e-26}; TH=${10:-2}
R=~/Source/rawpush.1326d/I1326-dh370/scan/full; V=${PYV:-/home/nathan/Source/venv-1326m/bin/python}; O=$R/lift/$TAG; mkdir -p $O
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $V -u ~/Source/choptuik-1326h/hp/form_s.py jump $O --D $D --states_s $S --deg ${DEG:-0} --held 0 --kfreeze $KF --mob $MOB --ks $KS --kc ${KC:-330} --delta fit --jac $JAC --res $RES --own 1 --tol $TOL --it_max 14 --threads $TH --disc 1 --ham 0 ${EXTRA} > ~/Source/out-1326d/logs/solve_$TAG.log 2>&1
echo "$TAG rc $?" >> ~/Source/out-1326d/logs/lift_all.log
