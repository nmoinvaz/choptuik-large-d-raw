#!/bin/zsh
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; J=~/outac23b/wind/wind_runs.jsonl
# Lambda = ceil(sup V / 2) + 1 : the a-priori bound
for spec in "p2_D6_xm2 349 12" "p2_D8_xm2 579 12" "p2_D4_xm2 667 12" "p2_D3_xm2 3630 25"; do
  set -- ${=spec}
  nice -n 10 python ks_det.py wind $O/$1.json -0.2 $2 $3 --h0=2 --tag=supV --jsonl=$J 2>&1 | grep -v Warn
done
