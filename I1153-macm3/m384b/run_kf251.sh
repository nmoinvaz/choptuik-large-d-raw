#!/bin/bash
# #1153: one pilot call at the D 3.020 M 384 seed with kfreeze 251 (t5, 2026-12-10). No --start_max: the pinned rows carry |F| 3.76.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3/m384b/D3.020kf251
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
caffeinate -is nice -n 10 python i1153/pilot.py $F/seed384_kf251_D3.0200.npz $F --it_max 1 --min_cut 10 --tol 1e-20 --tag kf251 --threads 8 >> $F/pilot.log 2>&1
echo "rc $?" > $F/run.exit
