#!/bin/bash
# w.sh NAME D,D,...: one points_walk worker
cd /home/nathan/Source/out-1326s5up
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec nice -n 14 /home/nathan/Source/venv-1326k/bin/python -u /home/nathan/Source/choptuik-1326s5up/hp/points_walk.py /home/nathan/Source/out-1326s5up/$1 --sol 5 --D $2 --states "$(cat ${STARTS:-starts.txt})" --allow_unraw $EXTRA >> /home/nathan/Source/out-1326s5up/$1.out 2>&1
