#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/whardy/solver/inner_conv
for m in "" weight diag commutator sup coupling e; do
  echo "=== mutate=$m"
  if [ -z "$m" ]; then nice -n 10 ~/venv/bin/python far_weighted.py check --state=$HOME/outhardy/states/u_13_90_100.npz 2>&1 | grep -v -i warn | grep -E "^ok|^FAIL"; echo "exit ${PIPESTATUS[0]}"
  else nice -n 10 ~/venv/bin/python far_weighted.py check --state=$HOME/outhardy/states/u_13_90_100.npz --mutate=$m 2>&1 | grep -v -i warn | grep -E "^ok|^FAIL"; echo "exit ${PIPESTATUS[0]}"; fi
done
