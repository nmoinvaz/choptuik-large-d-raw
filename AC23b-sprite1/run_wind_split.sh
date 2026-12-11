#!/bin/zsh
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; J=~/outac23b/wind/wind_runs.jsonl
# name Lambda Y
for spec in "e3_xm2 12 10" "e4_xm2 8 10" "e6_xm2 6 10" "e8_xm2 5 10" "p2_D3_xm2 80 25" "p2_D4_xm2 18 12" "p2_D6_xm2 7 12" "p2_D8_xm2 4.5 12"; do
  set -- ${=spec}
  # Re > 0 only
  nice -n 10 python ks_det.py wind $O/$1.json 0 $2 $3 --h0=0.4 --tag=re_gt_0 --jsonl=$J 2>&1 | grep -v Warn
  # the strip -0.2 < Re < 0
  nice -n 10 python ks_det.py wind $O/$1.json -0.2 0 $3 --h0=0.2 --tag=strip --jsonl=$J 2>&1 | grep -v Warn
  # twice the height, finer start
  nice -n 10 python ks_det.py wind $O/$1.json -0.2 $2 $(python -c "print(3*$3)") --h0=0.2 --tag=3Y_h0.2 --jsonl=$J 2>&1 | grep -v Warn
done
