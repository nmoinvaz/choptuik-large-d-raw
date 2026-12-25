#!/bin/bash
# stage 2b: the 32-point walk on to D 35 (2 threads) beside the 48-point lifts at D 46 and D 40 (2 threads)
. /home/nathan/Source/out-1326s5/env.sh
cd $O
echo "stage 2b start $(date -u '+%F %T')"
( scripts/lift.sh 46 $O/again2/D46.npz 2; while [ ! -f walk5b/D40.npz ]; do sleep 30; done; scripts/lift.sh 40 $O/walk5b/D40.npz 2 ) &
$PY -u $W/hp/fourth_low_walk.py walk5b --states "$O/again2/D4[5-9].npz,$O/walk5b/D*.npz" --sol 5 --to 35 --h 1 --threads 2 \
  --floor 5e-7 --scatter 1e-8 --up 1e-8 --down 1e-7 --allow_unraw >> walk5b.log 2>&1
echo "walk exit $? $(date -u '+%F %T')"
wait
echo "stage 2b end $(date -u '+%F %T')"
