#!/bin/bash
# step 5 of #373: arb cross-check of kappa_w on stored mapped states (cases A to C at 256 and 384 bits, D at 128 bits only
# if A to C are resolved). One process at a time. Run from the checkout (branch wip/i373).
set -u
PY=$HOME/Source/choptuik-large-d/.venv/bin/python
R=$HOME/Source/choptuik-large-d-raw-373
O=$R/I373-dh170
M=$O/mapped_states
cd $HOME/Source/choptuik-373
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for n in D10_24x21_v1 D20_24x21_v1 D20_24x21_v4; do
  echo "== $(date -u +%H:%M:%S) arb $n 256 384"
  nice -n 10 "$PY" solver/rt/rt_cond_w1.py $O/arb.jsonl --state $M/$n.npz --arb 256 --arb2 384
  echo "exit $?"
done
if [ "$(jq -s 'map(.resolved) | all' $O/arb.jsonl)" = true ] && [ "$(jq -s 'length' $O/arb.jsonl)" = 3 ]; then
  echo "== $(date -u +%H:%M:%S) arb D20_32x41_v1 128"
  nice -n 10 "$PY" solver/rt/rt_cond_w1.py $O/arb.jsonl --state $M/D20_32x41_v1.npz --arb 128
  echo "exit $?"
else
  echo "case D skipped: A to C not all resolved"
fi
echo "step5 done $(date -u +%H:%M:%S)"
