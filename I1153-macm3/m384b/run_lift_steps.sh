#!/bin/bash
# #1153 (t5 06:20 UTC): per-block residual at each step of the lift, 3.016 and 3.028. 2 threads, nice 10.
set -uo pipefail
L=$HOME/Source/choptuik-large-d-raw-i1153; M=$L/I1153-macm3/m384b; P=$HOME/Source/choptuik-large-d-raw-push/I1153-dh610
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
B=$L/I1153-macm3/desk/build_seed_rn.py
jd() { # state outdir tag [extra]
  caffeinate -is nice -n 10 python i1153/jac_diag.py $1 $2 --tag $3 --threads 2 --blocks_only --A 1.45e-3 "${@:4}" >> $2/run.log 2>&1
}
S16=$P/m317/D3.016/m317_D3.0160_M320.npz
S28=$P/march/mq_D3.0280_M320.npz
python $B $S16 $M/lift3016/id320_D3.0160.npz 320 >> $M/lift3016/run.log 2>&1
jd $M/lift3016/id320_D3.0160.npz $M/lift3016 S2id
jd $S28 $M/lift3028 S1src
python $B $S28 $M/lift3028/id320_D3.0280.npz 320 >> $M/lift3028/run.log 2>&1
jd $M/lift3028/id320_D3.0280.npz $M/lift3028 S2id
python $B $S28 $M/lift3028/seed384_D3.0280.npz 384 >> $M/lift3028/run.log 2>&1
jd $M/lift3028/seed384_D3.0280.npz $M/lift3028 S3seed
# S4: replan every segment at M 384 (the long one, last)
jd $M/seeds/seed384_from320_D3.0160.npz $M/lift3016 S4replan --replan_all
echo done > $M/lift3016/lift.exit
