#!/bin/zsh
cd ~/w361fd/solver/inner_conv; export PYTHONPATH=$PWD OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
ulimit -v 6800000
for m in none shift inverse; do
  A=(--Jc=90 --Mc=51 --M2=105 --d1=16 --rho=41/1024)
  [[ $m != none ]] && A+=(--mutate=$m)
  nice -n 10 ~/venv/bin/python -u ~/rev/nk_point_dev.py $HOME/out361fd/center_D2000c.json 2000 50 27 $A > ~/out361fd/realG_$m.log 2>&1
  echo "$m exit $?" >> ~/out361fd/realG_summary.txt
done
