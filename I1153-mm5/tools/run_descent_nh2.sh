#!/bin/bash
# the nh 3.0140 check again with descent_check.py saving dz and scanning lam down to 2^-26 (run 1 did not save dz)
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; export HP_REPO=$HOME/Source/choptuik-i1231r5
cd $HP_REPO/hp/i1153 || exit 2
nice -n 5 $HP_REPO/.venv/bin/python -u $RAW/tools/descent_check.py $RAW/states/seed_D3.0140_M384.npz $RAW/out/descent/nh3140.json --threads 16 > $RAW/out/descent/nh3140.log 2>&1
echo "$(date -u +%T) nh3140 run 2 exit $?" >> $RAW/out/descent/run.log
