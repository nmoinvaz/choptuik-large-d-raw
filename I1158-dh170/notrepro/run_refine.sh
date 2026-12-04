#!/bin/bash
# usage: run_refine.sh TREE_SOLVER_PROOF NAME TAG ARGS...   one refine rerun in the private tree, writing a new tag so the stored files stay
# stdout goes where the stored *_stdout.log would; time is measured around the whole process.
set -u
PROOF=$1; NAME=$2; TAG=$3; shift 3
PY=${PY:-$HOME/Source/choptuik-large-d/.venv/bin/python}
cd "$PROOF" || exit 9
t0=$(date +%s)
OPENBLAS_NUM_THREADS=1 nice -n 10 timeout 1800 "$PY" certify_M.py "$@" --tag="$TAG" > "logs/A_M_refine_${NAME}_${TAG}_stdout.log" 2>&1
rc=$?
echo "$NAME $TAG rc $rc sec $(( $(date +%s) - t0 ))" >> "$PROOF/../../rerun_status.txt"
