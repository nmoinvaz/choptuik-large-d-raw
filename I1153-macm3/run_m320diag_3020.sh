#!/bin/bash
# #1153 D 3.020: pivot and weak directions of the first Jacobian at dh610's converged M 320 state (t5's order 2026-12-09 ~03:05 UTC, cap 75 min).
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
P=$HOME/Source/choptuik-large-d-raw-push/I1153-dh610/march
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
caffeinate -is nice -n 10 python i1153/jac_diag.py $P/mqf_D3.0200_M320.npz $F/m320diag --tag diag320 --threads 8 --gmres 0 >> $F/m320diag_3020_pilot.log 2>&1
echo "rc $?" > $F/m320diag_3020.exit
