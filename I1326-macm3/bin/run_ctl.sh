#!/bin/sh
# #1272's winding cell (1,1) of the known-zero grid, again
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=$HOME/Source/out-1326x
cd $HOME/Source/choptuik-1326x/solver/proof || exit 1
caffeinate -is nice -n 19 $HOME/Source/venv-1274/bin/python -u m7_wind.py grid --tag=ctl --dir=$O/ctl \
  --A=2.7170,0.005,2 --w=0.9990,0.0025,2 --seed=0,0:$O/raw_in/I1272-mm5-wind/ctl_pts/i1_j1.json --procs=1
echo "exit $?"
