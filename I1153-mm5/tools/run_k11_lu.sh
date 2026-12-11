#!/bin/bash
# order (k11): is the f64 LU step accurate? J dz + F by the exact jvp: (a) M 512 without kfreeze (k9 run), the same mutated, and with kfreeze 460 (k11 run)
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
st=$R/states/k5_a_D3.0220_M512.npz; PY="nice -n 5 $HP_REPO/.venv/bin/python -u $R/tools/k11_lu_check.py"
$PY $st $R/out/weak/k9_k5_a_D3.0220_M512_X.npz $R/out/weak/k11_lu_nofreeze.json > $R/out/weak/k11_lu_nofreeze.log 2>&1; echo "$(date -u +%T) nofreeze exit $?" >> $R/out/weak/run_k11.log
$PY $st $R/out/weak/k9_k5_a_D3.0220_M512_X.npz $R/out/weak/k11_lu_nofreeze_mut.json --mutate > $R/out/weak/k11_lu_nofreeze_mut.log 2>&1; echo "$(date -u +%T) nofreeze mutated exit $?" >> $R/out/weak/run_k11.log
$PY $st $R/out/weak/k11_k5_a_D3.0220_M512_kf460_X.npz $R/out/weak/k11_lu_kf460.json --kfreeze 460 > $R/out/weak/k11_lu_kf460.log 2>&1; echo "$(date -u +%T) kf460 exit $?" >> $R/out/weak/run_k11.log
