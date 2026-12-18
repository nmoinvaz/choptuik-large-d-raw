#!/bin/bash
# The two lanes of the three-grid test (from the raw checkout's root): bash I1023-mac/grids/lanes.sh WORKTREE A|B
WT="$1"; G=I1023-mac/grids
if [ "$2" = A ]; then
  wait-arriba log --pattern "grid done" --timeout 60m $G/logs/perturb_101.log
  git -C $WT rev-parse HEAD > $G/logs/code_commit_grid4_101.txt
  bash $G/run_grid4.sh $WT 101
  git -C $WT rev-parse HEAD > $G/logs/code_commit_121.txt
  bash $G/run_121.sh $WT
else
  wait-arriba file $G/logs/sigma_141.exit --timeout 60m
  git -C $WT rev-parse HEAD > $G/logs/code_commit_grid141.txt
  bash $G/run_grid.sh $WT 141
  d=$(/Users/nathan/venv-314/bin/python -c "import numpy as np; print(len(np.load('$G/P_141.npz')['q']))")
  if [ "$d" != 4 ]; then
    git -C $WT rev-parse HEAD > $G/logs/code_commit_grid4_141.txt
    bash $G/run_grid4.sh $WT 141
  fi
fi
date -u "+%Y-%m-%d %H:%M:%S lane $2 done" >> $G/logs/lanes.log
