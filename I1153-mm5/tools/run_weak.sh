#!/bin/bash
# weak_dir.py at the M 384 seed, then at dh610's M 320 state (D 3.0140); one lane
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
until grep -q "run 2 exit" $RAW/out/descent/run.log; do sleep 3; done
for p in "seed_D3.0140_M384:$RAW/states/seed_D3.0140_M384.npz" "nh3140r_M320:$RAW/inputs/nh3140r_D3.0140_M320.npz"; do
  n=${p%%:*}; f=${p#*:}
  nice -n 5 $HP_REPO/.venv/bin/python -u $RAW/tools/weak_dir.py $f $RAW/out/weak/$n.json --w 8 --threads 14 > $RAW/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $RAW/out/weak/run.log
done
