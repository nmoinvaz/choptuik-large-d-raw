#!/bin/bash
# order (k11): lower bound of ||J||_2 at (a) M 512 with kfreeze 460 (and the mutated control), after run_k11_lu.sh
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
while pgrep -f run_k11_lu.sh >/dev/null; do sleep 10; done
st=$R/states/k5_a_D3.0220_M512.npz; PY="nice -n 5 $HP_REPO/.venv/bin/python -u $R/tools/k11_norm.py"
$PY $st $R/out/weak/k11_norm_kf460.json --kfreeze 460 > $R/out/weak/k11_norm_kf460.log 2>&1; echo "$(date -u +%T) norm kf460 exit $?" >> $R/out/weak/run_k11.log
