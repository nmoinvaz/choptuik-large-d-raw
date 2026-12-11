#!/bin/bash
# order (h): weak_dir.py at M 320 states, one lane, no run started after 03:00 UTC
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for p in "rn_mq_D3.0220_M320:$RAW/inputs/spectra/mq_D3.0220_M320.npz" "nh3125r_M320:$RAW/inputs/nh/nh3125r_D3.0125_M320.npz" "nh3120r_M320:$RAW/inputs/nh/nh3120r_D3.0120_M320.npz" "nh3130r_M320:$RAW/inputs/nh/nh3130r_D3.0130_M320.npz" "nh3115s_M320:$RAW/inputs/nh/nh3115s_D3.0115_M320.npz"; do
  n=${p%%:*}; f=${p#*:}
  [ "$(date -u +%H%M)" -ge 0300 ] && [ "$(date -u +%H)" -lt 12 ] && { echo "skip $n: past 03:00" >> $RAW/out/weak/run_h.log; continue; }
  nice -n 5 $HP_REPO/.venv/bin/python -u $RAW/tools/weak_dir.py $f $RAW/out/weak/$n.json --w 8 --threads 14 > $RAW/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $RAW/out/weak/run_h.log
done
