#!/bin/bash
# dd_map.sh IN.A.npz OUT.rts LOG: the map in double-double on one thread
cd /Users/nathan/Source/out-1326s4rt || exit 1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python /Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s4-conv/solver/rt/rt_shoot_map.py $1 $2 --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 --dd=1 > $3 2>&1
echo "exit $?" >> $3
date -u '+%H:%M' >> $3
cut -c1-260 $3
