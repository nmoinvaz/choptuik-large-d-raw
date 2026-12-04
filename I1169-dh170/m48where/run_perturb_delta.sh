#!/bin/bash
# unit: systemd-run --user --unit=i1169pertdelta -p MemoryMax=20G -p Nice=15 bash <this>
OUT=$(cd "$(dirname "$0")" && pwd)
cd /home/nathan/Source/choptuik-1169-bump/hp || exit 9
export PYTHONPATH=/home/nathan/Source/choptuik-1169-m48o-pkg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -u '+%F %T UTC start' > "$OUT/perturb_delta.log"
timeout 3000 /home/nathan/Source/choptuik-1169-bump-venv/bin/python "$OUT/jet_perturb_o48.py" \
  "$OUT/../bump/refs/anm-mac/jets_inputs/jets_inputs.json" "$OUT/jets_o48_pert_delta.npz" --nout=8 --draws=1 --only=delta >> "$OUT/perturb_delta.log" 2>&1
echo "perturb_delta $?" >> "$OUT/exit_codes.txt"
date -u '+%F %T UTC end' >> "$OUT/perturb_delta.log"
touch "$OUT/perturb_delta.done"
