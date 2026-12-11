#!/bin/zsh
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; J=~/outac23b/wind/wind_runs.jsonl
for spec in "e3_xm2 12 10" "e4_xm2 8 10" "e6_xm2 6 10" "e8_xm2 5 10" "p2_D3_xm2 80 25" "p2_D4_xm2 18 12" "p2_D6_xm2 7 12" "p2_D8_xm2 4.5 12"; do
  set -- ${=spec}
  nice -n 10 python ks_det.py wind $O/$1.json -0.2 $2 $3 --h0=0.4 --tag=main --jsonl=$J 2>&1 | grep -v Warn
done
