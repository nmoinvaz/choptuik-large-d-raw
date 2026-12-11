#!/bin/bash
# weak_dir.py at the rn D 3.022 M 384 seed, then at dh610's converged rn M 384 state; one lane
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for p in "rn_seed_D3.0220_M384:$RAW/states/seed_rn_D3.0220_M384.npz" "rn_conv_D3.0220_M384:$RAW/inputs/spectra/rn384_D3.0220_M384.npz"; do
  n=${p%%:*}; f=${p#*:}
  nice -n 5 $HP_REPO/.venv/bin/python -u $RAW/tools/weak_dir.py $f $RAW/out/weak/$n.json --w 8 --threads 14 > $RAW/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $RAW/out/weak/run_rn.log
  if [ "$n" = rn_seed_D3.0220_M384 ] && [ "$(date -u +%H%M)" -ge 0135 ] && [ "$(date -u +%H)" -lt 12 ]; then echo "skip B: past 01:35" >> $RAW/out/weak/run_rn.log; break; fi
done
