#!/bin/zsh
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; J=~/outac23b/wind/wind_runs.jsonl
which=$1
if [ "$which" = "A" ]; then
  nice -n 10 python ks_det.py wind $O/p3_D3_xm2.json -0.2 7100 100 --h0=2 --tag=p3_main --jsonl=$J 2>&1 | grep -v Warn
  nice -n 10 python ks_det.py wind $O/p3_D3_xm2.json 0 7100 100 --h0=2 --tag=re_gt_0 --jsonl=$J 2>&1 | grep -v Warn
  nice -n 10 python ks_det.py wind $O/p3_D3_xm2.json -0.2 0 100 --h0=0.2 --fit=-0.2,7100 --tag=strip --jsonl=$J 2>&1 | grep -v Warn
  nice -n 10 python ks_det.py wind $O/p3_D3_xm1.json -0.2 7100 100 --h0=2 --tag=xm1 --jsonl=$J 2>&1 | grep -v Warn
else
  nice -n 10 python ks_det.py wind $O/p3_D3_xm2.json -0.2 7100 300 --h0=1 --tag=3Y_h0.1 --jsonl=$J 2>&1 | grep -v Warn
  nice -n 10 python ks_det.py wind $O/p3_D3_xm3.json -0.2 7100 100 --h0=2 --tag=xm3 --jsonl=$J 2>&1 | grep -v Warn
fi
