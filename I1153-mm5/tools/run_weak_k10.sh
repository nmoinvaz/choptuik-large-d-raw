#!/bin/bash
# order (k10): weak_dir.py --plan asked --w 8, then k9_cross.py, on states/k10_c_D3.0220_M512.npz, 14 threads, cap 2 h each
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
n=k10_c_D3.0220_M512; st=$R/states/$n.npz
nice -n 5 timeout 7200 $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $st $R/out/weak/$n.json --w 8 --threads 14 --plan asked > $R/out/weak/$n.log 2>&1
rc=$?; echo "$(date -u +%T) $n weak_dir exit $rc" >> $R/out/weak/run_k10.log
[ $rc -ne 0 ] && exit $rc
nice -n 5 timeout 7200 $HP_REPO/.venv/bin/python -u $R/tools/k9_cross.py $st $R/out/weak/${n}_X.npz $R/out/weak/k10_cross_M512.json --threads 14 > $R/out/weak/k10_cross_M512.log 2>&1
rc=$?; echo "$(date -u +%T) $n cross exit $rc" >> $R/out/weak/run_k10.log
