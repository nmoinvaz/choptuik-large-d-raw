#!/bin/bash
# #1153 (t5 06:47): centre-block residual of the M 320 -> 384 seed at the D that lack one. Residual only; 2 threads, nice 10.
set -uo pipefail
L=$HOME/Source/choptuik-large-d-raw-i1153; M=$L/I1153-macm3/m384b; P=$HOME/Source/choptuik-large-d-raw-push/I1153-dh610
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
for e in "3.0240 march/mq_D3.0240_M320.npz" "3.0220 march/mq_D3.0220_M320.npz" "3.0190 m319/m319_D3.0190_M320.npz" "3.0170 m317/D3.017/m317_D3.0170_M320.npz" "3.0155 m317/D3.0155/m317_D3.0155_M320.npz"; do
  set -- $e
  python $M/desk/build_seed_rn_minrange.py $P/$2 $M/seedjumps/seed384_D$1.npz 384 >> $M/seedjumps/run.log 2>&1
  caffeinate -is nice -n 10 python i1153/jac_diag.py $M/seedjumps/seed384_D$1.npz $M/seedjumps --tag sj --threads 2 --blocks_only --A 1.45e-3 >> $M/seedjumps/run.log 2>&1
done
echo done > $M/seedjumps/run.exit
