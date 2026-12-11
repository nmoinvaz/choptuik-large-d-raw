#!/bin/bash
# order (k9): weak_dir.py --plan asked, then k9_cross.py, for each of M 256, 320, 512 in turn, 14 threads, a cap of 2 h per run
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for M in 256 320 512; do
  n=k5_a_D3.0220_M$M; st=$R/states/$n.npz
  nice -n 5 timeout 7200 $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $st $R/out/weak/k9_$n.json --w 8 --threads 14 --plan asked > $R/out/weak/k9_$n.log 2>&1
  rc=$?; echo "$(date -u +%T) $n weak_dir exit $rc" >> $R/out/weak/run_k9.log
  [ $rc -ne 0 ] && continue
  nice -n 5 timeout 7200 $HP_REPO/.venv/bin/python -u $R/tools/k9_cross.py $st $R/out/weak/k9_${n}_X.npz $R/out/weak/k9_cross_M$M.json --threads 14 > $R/out/weak/k9_cross_M$M.log 2>&1
  rc=$?; echo "$(date -u +%T) $n cross exit $rc" >> $R/out/weak/run_k9.log
done
