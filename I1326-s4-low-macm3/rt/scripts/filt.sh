#!/bin/bash
# filt.sh NAME A.npz HCUT: the float64 map with harmonics above HCUT projected out of every new Taylor coefficient
cd /Users/nathan/Source/out-1326s4rt || exit 1
HCUT=$3 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python src-filt/solver/rt/rt_shoot_map.py $2 filt/$1_h$3.rts --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > filt/$1_h$3.log 2>&1
echo "exit $?" >> filt/$1_h$3.log
echo "== $1 HCUT $3"; cut -c1-260 filt/$1_h$3.log | tail -3
