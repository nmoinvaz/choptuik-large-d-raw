#!/bin/bash
# series_to_grid --M=128 -> form A -> rt_shoot_map at M 96 -> regrid to M 32
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
D=$1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-1326rt3/low
R=/home/nathan/Source/out-1326rt3/rtshoot-default
N=0.07,0.2,0.3,0.4,0.5,0.6,0.8
[ -f g128_$D.npz ] || nice -n 14 $PY cv/series_to_grid.py make ser_$D.npz like_$D.npz g128_$D.npz --M=128 > g128_$D.log 2>&1
$PY ../work2/s2a.py g128_$D.npz A128_$D.npz > s2a128_$D.log 2>&1
nice -n 14 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py A128_$D.npz q96_$D.rts --M=96 --nodes=$N > q96_$D.log 2>&1
rc=$?
for M in 48 32; do $R regrid q96_$D.rts q${M}_$D.rts --M=$M --nodes=$N > /dev/null 2>&1; done
echo "$D conv $rc" >> conv128.status
