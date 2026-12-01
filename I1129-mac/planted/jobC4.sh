#!/bin/bash
# #1129 b_0's carry, D 1e3 a = 2: the grid test of the README's "K3 fails, and a grid test" (09:30 UTC). g, g at 160 bits
# and the 1e-10 plant on grids with kappa = 2 and kappa = 1 (p = 56); then jobC3's D 2000 series get the lane.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_c.txt; }
log jobC4 start
C=carry
for K in 2 1; do
  T=$C/grid_k${K}_D1000
  log $T start
  timeout $((K == 2 ? 7200 : 10800)) nice -n 10 $PY a1_step.py run fam_D1000_a2_b1302.npz $S/states/D1000.npz --lin=1 \
    --hk0=hrun/h_D1000_a2_k0.npz --plants=10 --m0=-38.34 --kappa=$K --json=$T.json > $T.log 2>&1; log $T "rc $? end"
done
log jobC4 done
log jobC2 "done (lane released by jobC4; jobC2 itself was stopped by hand at 09:29)"
exit
}
