#!/bin/bash
# lift2.sh D CUT ROUNDS IN TAG: rounds of one whole weak step at CUT on the grid ending at .8 and the strong directions' solve on the one ending at .9
cd ~/Source/out-1328d; d=$1 c=$2; s=${4:-st/n_${d}_qd.rts} py=~/Source/venv-1274/bin/python
for r in $(seq $3); do
    t=n_${d}_$5$r
    $py scratch/drop_nodes.py $s st/${t}_8.rts 0.8
    ./cut.sh q ${t}_leap st/${t}_8.rts st/${t}_leap.rts --prec=q --chord=1e-20 --inner=1e-20 --leap=1 --weak=80 --iter=1 --plan_tol=1e-42 --kt=50 --kc=90 --ks=220 --cut=$c --stage=st/${t}_leap.rts
    bin/rtshoot-q regrid st/${t}_leap.rts st/${t}_9.rts --nodes=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 || exit 1
    ./cut.sh q ${t}_strong st/${t}_9.rts st/${t}_qd.rts --prec=q --chord=1e-20 --weak=80 --iter=5 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-10,1e-14 || exit 1
    s=st/${t}_qd.rts
    echo "$(date -u '+%F %T') $t $(grep -h '^SOLVED' log/cut_${t}_strong.log | cut -c1-140)"
done
