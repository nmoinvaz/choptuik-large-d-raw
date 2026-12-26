#!/bin/bash
# chk.sh STATE...: center and horizon series check of each state, one process at low priority
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for s in "$@"; do echo "== $s"; nice -n 19 /home/nathan/Source/venv-1326k/bin/python /home/nathan/Source/choptuik-1326s5up-chk/hp/horizon_ks_check.py $s --kc2=420 2>&1 | tail -n 6 | cut -c1-250; echo "exit ${PIPESTATUS[0]}"; done
