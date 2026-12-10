#!/bin/bash
# #1153 C1': jac_diag --w 16 on the D 3.020 M 384 seed, with the weak directions' centre harmonics (t5, 2026-12-10).
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
caffeinate -is nice -n 10 python i1153/jac_diag.py $F/rn/seed384_from320_D3.0200.npz $F/m384b/diag3020 --tag diag384w16 --threads 8 --gmres 0 --w 16 >> $F/m384b/diag3020/run.log 2>&1
echo "rc $?" > $F/m384b/diag3020/run.exit
