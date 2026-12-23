#!/bin/sh
# 3 x 2 grid around the estimated M = 7 zero of x2 (cell 0) and the cell beside it (cell 1); resumable
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326x
cd $HOME/Source/choptuik-1326x/solver/proof || exit 1
caffeinate -is nice -n 19 $HOME/Source/venv-1274/bin/python -u m7_wind.py grid --tag=x2 --dir=$O/grid \
  --A=3.472,0.016,3 --w=0.195,0.012,2 --seed=0,1:$O/m7x2/p1.json --procs=2 --procs_file=$O/grid/procs --num_rate=4 --tol=1e-4 --agree=1e-2
echo "exit $?"
