#!/bin/bash
# step 3 of #373: weight sensitivity at the step 2 states, and D 20 / D 4 / D 10 mapped cases, f64, one process at a time
set -u
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
S=solver/rt/rt_cond_w1.py
R=$HOME/Source/choptuik-large-d-raw-373
O=$R/I373-dh170
R91=$R/I91-mac
cd $HOME/Source/choptuik-373
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
run() { echo "== $(date -u +%H:%M:%S) $*"; "$PY" "$S" "$@"; echo "exit $?"; }
# group A
run $O/sens.jsonl $R91/D4/res4_D4.0000_48x61.npz --sens
run $O/sens.jsonl $R91/cont/cont10_D10.0000_32x61.npz --sens
run $O/sens.jsonl $R91/cont/cont10_D4.0000_48x81.npz --sens
run $O/sens.jsonl $R91/cont/cont10_D10.0000_48x81.npz --sens
# group B
for g in 24x21 32x41 32x61; do
  run $O/mapped.jsonl --profile $R91/profiles/gg_D20.0437_M32_Ng64.npz --grid=$g --perturb=1.1e-16 --sens
done
run $O/mapped.jsonl --profile $R91/profiles/gg_D10_M48_Ng48.npz --grid=24x21 --perturb=1.1e-16 --sens
run $O/mapped.jsonl $R91/D4/res4_D4.0000_48x61.npz --grid=32x61 --perturb=1.1e-16 --sens
echo "step3 done $(date -u +%H:%M:%S)"
