#!/bin/zsh
~/outac23b/run_wind_small.sh > ~/outac23b/wind/main_small.log 2>&1
~/outac23b/run_wind_split.sh > ~/outac23b/wind/split.log 2>&1
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; J=~/outac23b/wind/wind_runs.jsonl
nice -n 10 python ks_det.py wind $O/p2_D3_xm2.json -0.2 0 25 --h0=0.2 --fit=-0.2,80 --tag=strip --jsonl=$J 2>&1 | grep -v Warn > ~/outac23b/wind/p2_D3_strip.log
~/outac23b/run_wind_supv.sh > ~/outac23b/wind/supv.log 2>&1
