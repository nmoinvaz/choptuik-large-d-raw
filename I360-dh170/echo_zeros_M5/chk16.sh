#!/bin/bash
PY=/home/nathan/Source/venv-m937/bin/python
B=/home/nathan/Source/out-360s5/boxes/box_M5_s2b_1e-16.json
FD=/home/nathan/Source/choptuik-360s5/solver/proof/data/A_M2_fd_M5_s2b.json
for c in "controls --box=$B" "d2check --box=$B --fd=$FD" "d2check --box=$B --fd=$FD --mutate=fd" "krawczyk --box=$B --hier" "krawczyk --box=$B --mutate=hier --hier"; do
  echo "=== $c"; $PY certify_M2.py $c 2>&1 | cut -c1-300 | tail -25; echo "exit ${PIPESTATUS[0]}"
done
