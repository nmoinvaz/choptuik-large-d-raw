#!/bin/bash
# #1153 D 3.020 at M 384: first Jacobian (pivots, weak directions, linear model) at the march start rq384s, the state call 1 stopped on.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
caffeinate -is nice -n 10 python i1153/jac_diag.py $F/stepq384/rq384s_D3.0200_M384.npz $F/stepq384diag --tag diagrq --threads 8 --gmres 0 >> $F/stepq384diag_pilot.log 2>&1
echo "rc $?" > $F/stepq384diag.exit
