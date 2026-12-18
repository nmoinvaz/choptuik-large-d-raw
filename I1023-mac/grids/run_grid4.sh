#!/bin/bash
# Context of #1023's three-grid test on a grid with d_N != 4: rt_xcount's top four directions held.
#   bash I1023-mac/grids/run_grid4.sh WORKTREE N      (from the raw checkout's root; needs grids/x/X_N.npz)
WT="$1"; N="$2"
G=I1023-mac/grids
PY="nice -n 10 /Users/nathan/venv-314/bin/python"
C=$G/states/U0_$N.npz
$PY $WT/solver/rt/rt_xcount.py $G/x/X_$N.npz --save_P $G/P4_$N.npz --save_k 4 > $G/logs/xcount4_$N.log 2>&1
echo $? > $G/logs/xcount4_$N.exit
for k in 0 1 2 3; do
  $PY $WT/solver/rt/rt_perturb.py $C $G/states/c${N}q4_P${k}_d1e-17.npz --dir $G/P4_$N.npz --dir_k $k --delta 1e-17 \
      >> $G/logs/perturb4_$N.log 2>&1
done
bash $G/run_rt.sh $WT H0q4_$N $C --q $G/P4_$N.npz --q_k all --ref $C
tags=""
for k in 0 1 2 3; do
  bash $G/run_rt.sh $WT Hq4_${N}_P$k $G/states/c${N}q4_P${k}_d1e-17.npz --q $G/P4_$N.npz --q_k all --ref $C
  tags="$tags${tags:+,}Hq4_${N}_P$k"
done
$PY $WT/solver/rt/rt_held_map.py . $G/runs/runs.jsonl $G/P4_$N.npz $tags --floor H0q4_$N > $G/logs/map4_$N.log 2>&1
echo $? > $G/logs/map4_$N.exit
date -u '+%Y-%m-%d %H:%M:%S grid4 done' >> $G/logs/perturb4_$N.log
