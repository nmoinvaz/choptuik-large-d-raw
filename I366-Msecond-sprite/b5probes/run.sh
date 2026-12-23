#!/bin/bash
cd ~/w366n/solver/proof
P=$HOME/out366n/p3/probe
PY=$HOME/venv/bin/python
for L in 50 45 40; do
  nice -n 10 $PY b5_bounds.py --kappa=0.3 --Z=0.0089 --rp=0.14 --n0exp=$L --box=2e-6,1e-6 --delta=1,2000,10,20 --json=$P/b5x_L$L.json > $P/b5x_L$L.log 2>&1
  echo "b5x L=$L exit $?" >> $P/done.txt
done
for L in 50 45; do
  nice -n 10 $PY b5_bounds.py --kappa=0.3 --Z=0.0020936 --rp=0.139 --n0exp=$L --box=1.01e-6,1e-6 --rhoW=1e6 --delta=1,2000,10,20 --json=$P/start_L$L.json > $P/start_L$L.log 2>&1
  echo "start L=$L exit $?" >> $P/done.txt
done
