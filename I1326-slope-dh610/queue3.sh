#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326s
PY=$HOME/Source/venv-1274/bin/python
cd $HOME/Source/choptuik-1326s/solver/inner_pert
for m in drop coupling q1y q1c start; do
  s=$(date -u +%H:%M)
  nice -n 19 $PY first_order_mp.py check --M=3 --rho=0.12 --mutate=$m --out=$O/runs/ctl3_M3_$m.json > $O/runs/ctl3_M3_$m.stdout 2>&1
  rc=$?
  echo "$s-$(date -u +%H:%M) ctl $m exit $rc"
done
nice -n 19 $PY first_order_mp.py check --M=3 --rho=0.12 --out=$O/runs/ctl3_M3_none.json > $O/runs/ctl3_M3_none.stdout 2>&1
echo "unmutated M3 exit $?"
