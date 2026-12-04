#!/bin/bash
# the 6.4.0 half of run_dump.sh, started beside the 6.8.0 half to save time (the runner was stopped after its first dump began)
J=$(cd "$(dirname "$0")" && pwd)
REF=$J/../refs/anm-mac/jets_inputs/jets_inputs.json
cd /home/nathan/Source/choptuik-1169-bump/hp || exit 9
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
echo "# $(date -u '+%F %T') old /home/nathan/Source/choptuik-1157/.venv/bin/python"
nice -n 15 /home/nathan/Source/choptuik-1157/.venv/bin/python $J/jet_dump.py $REF $J/jets_old.npz > $J/dump_old.log 2>&1
echo "dump_old $?" >> $J/exit_codes.txt
echo "# $(date -u '+%F %T') done"
