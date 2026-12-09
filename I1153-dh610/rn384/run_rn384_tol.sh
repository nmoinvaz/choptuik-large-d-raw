#!/bin/bash
# #1153 (t5's hc 2026-12-09 ~04:20 UTC): the no-Newton call after two Newton steps, so the record says converged by the |F| < tol test.
# Resumes from the checkpoint with --it_max 3; the loop's first test |F| < tol ends it before any Newton step. Usage: run_rn384_tol.sh D
set -uo pipefail
D=$1
O=$HOME/Source/choptuik-large-d-raw/I1153-dh610/rn384
source $HOME/Source/venv-1153/bin/activate
export OPENBLAS_NUM_THREADS=1
cd $HOME/Source/choptuik-1153-renode/hp
nice -n 10 python3 i1153/pilot.py $O/seed384_from320_D$D.npz $O --it_max 3 --tag rn384 \
  --threads 6 --start_max 0.4 --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $O/rn384_D${D}_pilot.log 2>&1
echo "$? $(jq -r '.reason+" "+(.converged|tostring)' $O/rn384_D${D}_M384.json)" > $O/rn384_D${D}_tol.exit
