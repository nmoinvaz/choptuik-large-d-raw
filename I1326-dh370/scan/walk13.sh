#!/bin/bash
# walk13.sh LISTFILE TH SUFFIX D...: k13 base walk at M 48 (kc 330): each D from the last four states in LISTFILE (deg 3 in 1/(D-2)),
# appends the new state to LISTFILE; stops at the first D that does not converge
LIST=$1; TH=$2; SUF=$3; shift 3
R=~/Source/rawpush.1326d/I1326-dh370/scan/full/lift
for D in "$@"; do
  S=$(tail -4 $LIST | paste -sd, -)
  TAG=M48_k13_D${D}_${SUF}
  DEG=3 KC=330 bash ~/Source/out-1326d/solve.sh $TAG $D $S 1 200 13 dd qd 1e-26 $TH
  grep -q "^  converged;" ~/Source/out-1326d/logs/solve_$TAG.log || { echo "$TAG not converged: walk stops" >> ~/Source/out-1326d/logs/lift_all.log; exit 1; }
  echo $R/$TAG/jump_s_D$(printf %.4f $D).npz >> $LIST
done
