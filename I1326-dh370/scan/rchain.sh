#!/bin/bash
# rchain.sh D M START BASEK THREADS REF K...: ratio-start ladder; each rung sets harmonics BASEK+2..K from the per-k ratios of REF (A[,B]) and re-solves; stops at a failure
D=$1; M=$2; S=$3; B=$4; TH=$5; REF=$6; shift 6
R=~/Source/rawpush.1326d/I1326-dh370/scan/full
for K in "$@"; do
  if [ "$K" = none ]; then NK=$((M-1)); [ $((NK%2)) = 0 ] && NK=$((NK-1)); KFZ=none; else NK=$K; KFZ=$K; fi
  TAG=M${M}_k${K}rs_D${D}c${KC:-600}${SUF}
  : > ~/Source/out-1326d/logs/solve_$TAG.log 2>/dev/null; KFZ=$KFZ ~/Source/out-1326d/rsolve.sh $TAG $D $M $S $((B+2)) $NK $B $TH --ref=$REF
  grep -q "^  converged;" ~/Source/out-1326d/logs/solve_$TAG.log || { echo "$TAG not converged: chain stops" >> ~/Source/out-1326d/logs/lift_all.log; exit 1; }
  S=$(ls $R/lift/$TAG/jump_s_D*.npz | head -1); B=$NK
done
