#!/bin/bash
# order (j): weak_dir.py at D 3.04315, tilted chart, M 384 then M 512 (stored converged states of #1231), one lane
RAW=$HOME/Source/choptuik-large-d-raw; R=$RAW/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for p in "t343_D3.04315_M384:$RAW/I1231-mm5e/inputs/pilot_D3.043150_M384.npz" "t343_D3.04315_M512:$RAW/I1231-mm5e/out/pilot_D3.043150_M512.npz"; do
  n=${p%%:*}; f=${p#*:}
  nice -n 5 $HP_REPO/.venv/bin/python -u $R/tools/weak_dir.py $f $R/out/weak/$n.json --w 8 --threads 14 > $R/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $R/out/weak/run_j.log
done
