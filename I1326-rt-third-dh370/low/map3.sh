#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-1326rt3/low
D=$1
[ -f g96_$D.npz ] || nice -n 14 $PY cv/series_to_grid.py make ser_$D.npz like_$D.npz g96_$D.npz --M=96 > g96_$D.log 2>&1
$PY ../work2/s2a.py g96_$D.npz A96_$D.npz > s2a96_$D.log 2>&1
( time nice -n 14 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py A96_$D.npz m96_$D.rts --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.8 ) > map96_$D.log 2>&1
echo "$D map $?" >> map3.status
