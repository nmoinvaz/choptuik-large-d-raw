#!/bin/bash
# usage: degsel.sh D OUTDIR STATES  -- plain starts of degree 6..9 and their start |F|
D=$1; O=$2; ST=$3
HP=$HOME/Source/choptuik-1326m/hp; PY=$HOME/Source/venv-1326m/bin/python; IN=$HOME/Source/in-1326m/inputs/second.json
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
cd $HP
for g in 6 7 8 9; do
  PYTHONPATH=$HP nice -n 19 $PY second_walk.py $IN $O/D${D}_g$g.npz --D=$D --states=$ST --deg=$g --plain=1 > $O/g$g.log 2>&1
  PYTHONPATH=$HP nice -n 19 $PY $HOME/Source/out-1326m/startF.py $O/D${D}_g$g.npz >> $O/F.txt 2>&1
done
echo done >> $O/F.txt
