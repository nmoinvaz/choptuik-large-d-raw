#!/bin/bash
# the jets as arrays under both builds: 6.4.0 (the venv of #1157, hp f3ef2182) and 6.8.0 (the bump venv), same hp source
J=$(cd "$(dirname "$0")" && pwd)
REF=$J/../refs/anm-mac/jets_inputs/jets_inputs.json
cd /home/nathan/Source/choptuik-1169-bump/hp || exit 9
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for v in new old; do
  case $v in new) PY=/home/nathan/Source/choptuik-1169-bump-venv/bin/python;; old) PY=/home/nathan/Source/choptuik-1157/.venv/bin/python;; esac
  echo "# $(date -u '+%F %T') $v $PY"
  nice -n 10 $PY $J/jet_dump.py $REF $J/jets_$v.npz > $J/dump_$v.log 2>&1; echo "dump_$v $?" >> $J/exit_codes.txt
done
echo "# $(date -u '+%F %T') done"
