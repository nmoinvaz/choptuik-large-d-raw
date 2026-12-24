#!/bin/bash
# kchain.sh D M START MOB KS THREADS JAC RES TOL KS...: kfreeze steps, each deg 0 from the one before; stops at the first failure
D=$1; M=$2; S=$3; MOB=$4; KS=$5; TH=$6; JAC=$7; RES=$8; TOL=$9; shift 9
R=~/Source/rawpush.1326d/I1326-dh370/scan/full
for k in "$@"; do
  TAG=M${M}_k${k}_D${D}${TAGX}
  ~/Source/out-1326d/solve.sh $TAG $D $S $MOB $KS $k $JAC $RES $TOL $TH
  if grep -q "NOT converged" ~/Source/out-1326d/logs/solve_$TAG.log || ! grep -q "converged;" ~/Source/out-1326d/logs/solve_$TAG.log; then echo "$TAG FAILED" >> ~/Source/out-1326d/logs/lift_all.log; break; fi
  S=$R/lift/$TAG/jump_s_D$D.0000.npz; [ -f "$S" ] || S=$(ls $R/lift/$TAG/jump_s_D$D*.npz | head -1)
done
