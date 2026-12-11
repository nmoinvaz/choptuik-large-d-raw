#!/bin/bash
# order (k11): weak_dir.py --dense --kfreeze K --plan asked --w 8 on (a) K 460, (c) K 460, (a) K 384 at M 512, 14 threads, alone; 4 h deadline for all
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5 HP_DENSE_M_MAX=512
cd $HP_REPO/hp/i1153 || exit 2
end=$(( $(date +%s) + 14400 ))
for job in "k5_a_D3.0220_M512 460" "k10_c_D3.0220_M512 460" "k5_a_D3.0220_M512 384"; do
  set -- $job; n=k11_${1}_kf$2; left=$(( end - $(date +%s) )); [ $left -gt 7200 ] && left=7200; [ $left -lt 300 ] && break
  nice -n 5 timeout $left $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $R/states/$1.npz $R/out/weak/$n.json --w 8 --threads 14 --plan asked --dense --kfreeze $2 > $R/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $R/out/weak/run_k11.log
done
