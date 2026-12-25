#!/bin/bash
# hp.sh SCRIPT ARGS...: a worktree hp script with the task's environment and priority
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
script=$1; shift
exec caffeinate -is nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python -u "/Users/nathan/Source/choptuik-1328s4/hp/$script" "$@"
