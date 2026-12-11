#!/bin/bash
# order (k11) step 1: dense f64 Jacobian and kfreeze in weak_dir.py at M 192 (rnq_D3.0220_M192): T1 dense, no kfreeze (must equal the block run, k7 pilot); T2 kfreeze 172; T3 kfreeze 40 (control: must change |F| and sigma)
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5 HP_DENSE_M_MAX=192
cd $HP_REPO/hp/i1153 || exit 2
st=$R/states/rnq_D3.0220_M192.npz
for t in "T1" "T2 --kfreeze 172" "T3 --kfreeze 40"; do
  set -- $t; n=k11_test_$1
  nice -n 5 timeout 3600 $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $st $R/out/weak/$n.json --w 4 --iters 8 --threads 14 --plan asked --dense ${2:+$2 $3} > $R/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $R/out/weak/run_k11_test.log
done
