#!/bin/bash
# step 6 of #373: perturbation test of the D 4 48x81 state, which step 3 ran with --sens only
set -u
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
S=solver/rt/rt_cond_w1.py
R=$HOME/Source/choptuik-large-d-raw-373
O=$R/I373-dh170
cd $HOME/Source/choptuik-373
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
run() { echo "== $(date -u +%H:%M:%S) $*"; "$PY" "$S" "$@"; echo "exit $?"; }
run $O/step6.jsonl $R/I91-mac/cont/cont10_D4.0000_48x81.npz --perturb=1.1e-16
run $O/step6_control.jsonl $R/I91-mac/cont/cont10_D4.0000_48x81.npz --perturb=1e-4
echo "step6 done $(date -u +%H:%M:%S)"
