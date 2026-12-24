#!/bin/bash
# lift STATE (M 32, kfreeze 13) of D to M and re-solve deg 0: lift.sh D STATE MOB KS M KF [JAC RES TOL THREADS]
D=$1; S=$2; MOB=$3; KS=$4; M=$5; KF=$6; JAC=${7:-dd}; RES=${8:-qd}; TOL=${9:-1e-26}; TH=${10:-2}
R=~/Source/rawpush.1326d/I1326-dh370/scan/full; V=/home/nathan/Source/venv-1326m/bin/python; O=$R/lift/M${M}_k${KF}_D$D
mkdir -p $O; L=~/Source/out-1326d/logs/lift_M${M}_k${KF}_D$D
$V ~/Source/out-1326d/resample_m.py $S $O/seed.npz $M > ${L}_seed.log 2>&1
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $V -u ~/Source/choptuik-1326h/hp/form_s.py jump $O --D $D --states_s $O/seed.npz --deg 0 --held 0 --kfreeze $KF --mob $MOB --ks $KS --kc ${KC:-330} --delta fit --jac $JAC --res $RES --own 1 --tol $TOL --it_max 14 --threads $TH --disc 1 --ham 0 > $L.log 2>&1
echo "M $M k $KF D $D rc $?" >> ~/Source/out-1326d/logs/lift_all.log
