#!/bin/bash
# order (i): weak_dir.py on cut-down rn states and perturbed nh states, one lane
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for p in "rn_q_D3.0220_M256:$RAW/states/rnq_D3.0220_M256.npz" "rn_q_D3.0220_M192:$RAW/states/rnq_D3.0220_M192.npz" "nh3120r_pert1e-6_M320:$RAW/states/nh3120r_pert1e-6_M320.npz" "nh3120r_pert1e-3_M320:$RAW/states/nh3120r_pert1e-3_M320.npz"; do
  n=${p%%:*}; f=${p#*:}
  [ "$(date -u +%H%M)" -ge 0355 ] && [ "$(date -u +%H)" -lt 12 ] && { echo "skip $n: past 03:55" >> $RAW/out/weak/run_i.log; continue; }
  nice -n 5 $HP_REPO/.venv/bin/python -u $RAW/tools/weak_dir.py $f $RAW/out/weak/$n.json --w 8 --threads 14 > $RAW/out/weak/$n.log 2>&1
  echo "$(date -u +%T) $n exit $?" >> $RAW/out/weak/run_i.log
done
