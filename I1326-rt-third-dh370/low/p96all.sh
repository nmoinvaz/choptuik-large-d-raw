#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
D=$1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-1326rt3/low
R=/home/nathan/Source/out-1326rt3/rtshoot-default
N=0.07,0.2,0.3,0.4,0.5,0.6,0.8
nice -n 14 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py A128_$D.npz p96_$D.rts --M=96 --cut=13 --nodes=$N > p96_$D.log 2>&1
rc=$?
$R regrid p96_$D.rts p32_$D.rts --M=32 --nodes=$N > p32_$D.log 2>&1
echo "$D p32 $rc $?" >> p32.status
