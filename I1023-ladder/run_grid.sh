#!/bin/bash
# One grid of notes/RT_FORMULATION.md 14.2: bash run_grid.sh WORKTREE NAME START ROUGH SMOOTH [root options]
# from this folder: the root at 320 bits (roots/NAME.npz), then its solutions (dirs/NAME/), a log and exit code each.
WT="$1"; NAME="$2"; START="$3"; ROUGH="$4"; SMOOTH="$5"; shift 5
PY="nice -n 10 /Users/nathan/venv-314/bin/python -u $WT/solver/rt/rt_ladder.py"
mkdir -p roots dirs logs
git -C "$WT" rev-parse HEAD > logs/commit_$NAME.txt
if [ ! -f roots/$NAME.npz ]; then
  timeout 1500 $PY root "$START" --out roots/$NAME.npz "$@" > logs/root_$NAME.log 2>&1; rc=$?
  echo $rc > logs/root_$NAME.exit; [ $rc = 0 ] || exit $rc
fi
[ "$ROUGH" = 0 ] && exit 0
timeout 2400 $PY dirs roots/$NAME.npz --out dirs/$NAME --rough $ROUGH --smooth $SMOOTH >> logs/dirs_$NAME.log 2>&1; rc=$?
echo $rc > logs/dirs_$NAME.exit
exit $rc
