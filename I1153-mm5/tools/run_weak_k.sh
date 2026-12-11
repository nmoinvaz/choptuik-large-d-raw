#!/bin/bash
# order (k2): weak_dir.py on the closest designed / fixed-tilt pair at M 384, one lane
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for n in rn384_D3.0280_M384 q384_D3.0320_M384; do
  nice -n 5 $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $R/states/$n.npz $R/out/weak/k_$n.json --w 8 --threads 14 > $R/out/weak/k_$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $R/out/weak/run_k.log
done
