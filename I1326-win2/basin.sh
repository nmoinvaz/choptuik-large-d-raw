#!/bin/bash
# how far off a start the held solve takes at D 1291: the known solution's seed with K_1 dropped (p1 4.1e-3 off; built on the Mac)
cd "$(dirname "$0")"; W=$(pwd -W); HP=C:/Users/nathan/Source/choptuik-second/hp; PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
mkdir -p basin_D1291; cd $HP
timeout 3000 $PY -u form_s.py jump $W/basin_D1291 --D 1291 --states_s $W/seeds/g1291_mut.npz --deg 0 --held 1 --mob 8.0 --ks 1954 --kc 220 --delta fit \
  --tol 1e-300 --it_max 12 --threads 4 --disc 0 --ham 0 > $W/basin_D1291/jump.log 2>&1
echo "rc $?" >> $W/basin_D1291/jump.log
