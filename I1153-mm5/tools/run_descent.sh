#!/bin/bash
# descent_check.py on the nh 3.0140 M 384 seed, then on the rn 3.022 M 384 seed (control); one lane
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
for p in "nh3140 $RAW/states/seed_D3.0140_M384.npz" "rn3022 $RAW/states/seed_rn_D3.0220_M384.npz"; do
  set -- $p 2>/dev/null; t=${p%% *}; f=${p#* }
  nice -n 5 $HP_REPO/.venv/bin/python -u $RAW/tools/descent_check.py $f $RAW/out/descent/$t.json --threads 16 > $RAW/out/descent/$t.log 2>&1
  echo "$(date -u +%T) $t exit $?" >> $RAW/out/descent/run.log
done
