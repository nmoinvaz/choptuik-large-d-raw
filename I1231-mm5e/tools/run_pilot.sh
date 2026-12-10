#!/bin/bash
# one pilot.py solve of the seed at M 512 (tilted chart), 12 h cap, dh610's flags (pilot_D3.043150_M384.log), tol 1e-28
RAW=$HOME/Source/choptuik-large-d-raw/I1231-mm5e
cd $HOME/Source/choptuik-i1231r5/hp/i1153 || exit 2
echo "$(date -u '+%F %T') UTC start, main $(git -C ../.. rev-parse --short=9 HEAD), host $(hostname)" >> $RAW/out/run.log
timeout 43200 $HOME/Source/choptuik-i1231r5/.venv/bin/python -u pilot.py $RAW/states/seed_D3.043150_M512.npz $RAW/out \
  --threads 10 --replan --tol 1e-28 --accept 1e-20 --floor_ratio 0.1 --tol_step 1e-30 --hmax 0.05 --A 1.45e-3 --kappa 5.5 \
  --floor_cut 10 --floor_dz 1e-12 --it_max 8 --tag pilot >> $RAW/out/stdout.log 2>&1
echo "$(date -u '+%F %T') UTC end, rc $?" >> $RAW/out/run.log
