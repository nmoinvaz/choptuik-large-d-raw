#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-1326rt3/work2
p=$1; M=${2:-96}
$PY s2a.py grid_$p.npz gridA_$p.npz > s2a_$p.log 2>&1
( time nice -n 14 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py gridA_$p.npz st${M}_$p.rts --M=$M ) > mapB_${p}_$M.log 2>&1
echo "$p $M rc $?" >> mapB.status
