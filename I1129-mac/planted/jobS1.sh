#!/bin/bash
# #1129 Taylor-step route: the planted stepper (raw README, criteria written 2026-12-01 03:06 UTC), a = 2.
# D 250, then D 1e3; light (nice 15), one process; each run capped at 4 h.
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
export PYTHONPATH=$S/site1129b
mkdir -p step
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_step.txt; }
st() { # tag npz state
  log $1 start
  timeout 14400 nice -n 15 $PY a1_step.py run $2 $3 --json=step/$1.json > step/$1.log 2>&1; log $1 "rc $? end"
}
st run_D250 fam_D250_a2_b641.npz $S/states/D250.npz
st run_D1000 fam_D1000_a2_b1302.npz $S/states/D1000.npz
log jobS1 done
exit
}
