#!/bin/sh
# seeds64.sh : the 64-point walk's start states in seed64/: D 30 as solved on 64 points, and the 48-point states of D 32,
# 35 and 40 moved to 64 points with the last node at 0.8 (noise/lastnode.py; guesses only, never rows)
cd /Users/nathan/Source/out-1328s4 && mkdir -p seed64
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 RAYON_NUM_THREADS=5
P=/Users/nathan/Source/venv-1328s4/bin/python
cp run80/D30.npz seed64/D30.npz
for s in lift48/D32 top33/D35 lift48/D40; do
  D=$(basename $s)
  $P -c "import sys; sys.path.insert(0, '/Users/nathan/Source/choptuik-1328s4/hp'); from fourth_low_walk import extend
import shutil; shutil.copy('$s.quot.json', 'seed64/$D.quot.json'); extend('seed64/$D.quot.json', 33)" || exit 1
  nice -n 12 $P -u noise/lastnode.py $s.npz seed64/$D.quot.json 64 0.8 seed64/$D.npz || exit 1
done
