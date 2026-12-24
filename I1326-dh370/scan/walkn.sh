#!/bin/bash
# walkn.sh LISTFILE TH M KF SUF D...: walk of M-point states at kfreeze KF (kc 330): each D from the last up to four states in LISTFILE
# (degree n-1 in 1/(D-2)), appends the new state; stops at the first D that does not converge
LIST=$1; TH=$2; M=$3; KF=$4; SUF=$5; shift 5
R=~/Source/rawpush.1326d/I1326-dh370/scan/full/lift
for D in "$@"; do
  N=$(tail -4 $LIST | wc -l); S=$(tail -4 $LIST | paste -sd, -)
  TAG=M${M}_k${KF}_D${D}_${SUF}
  : > ~/Source/out-1326d/logs/solve_$TAG.log
  DEG=$((N-1)) KC=330 PYV=${PYV} bash ~/Source/out-1326d/solve.sh $TAG $D $S 1 200 $KF dd qd 1e-26 $TH
  grep -q "^  converged;" ~/Source/out-1326d/logs/solve_$TAG.log || { echo "$TAG not converged: walk stops" >> ~/Source/out-1326d/logs/lift_all.log; exit 1; }
  echo $R/$TAG/jump_s_D$(printf %.4f $D).npz >> $LIST
done
