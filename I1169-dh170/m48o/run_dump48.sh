#!/bin/bash
# the M 48 octo-double jets (and the same build's qd jets) of the stored inputs, with the throwaway build's hpkernel in front
# of the bump venv's on PYTHONPATH (not python -I). Unit: systemd-run --user --unit=i1169o48 -p MemoryMax=20G -p Nice=15
OUT=$(cd "$(dirname "$0")" && pwd)
cd /home/nathan/Source/choptuik-1169-bump/hp || exit 9
export PYTHONPATH=/home/nathan/Source/choptuik-1169-m48o-pkg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -u '+%F %T UTC start' > "$OUT/dump48.log"
timeout 7200 /home/nathan/Source/choptuik-1169-bump-venv/bin/python "$OUT/../bump/jetsize/jet_dump_o48.py" \
  "$OUT/../bump/refs/anm-mac/jets_inputs/jets_inputs.json" "$OUT/jets_o48.npz" --nouts=8,20 --qd=1 >> "$OUT/dump48.log" 2>&1
echo "dump48 $?" >> "$OUT/exit_codes.txt"
date -u '+%F %T UTC end' >> "$OUT/dump48.log"
touch "$OUT/dump48.done"
