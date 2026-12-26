#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-1326rt3/low
nice -n 14 $PY cv/series_to_grid.py make ser_10.npz like_10.npz g128_10.npz --M=128 > g128_10.log 2>&1
$PY ../work2/s2a.py g128_10.npz A128_10.npz > s2a128_10.log 2>&1
/usr/bin/time -f "%e s" nice -n 14 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py A128_10.npz q96_10.rts --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.8 > q96_10.log 2>&1
echo "exit $?" >> c128.status
