#!/bin/bash
# stage 2a: the 32-point walk on from D 43.5 to D 40, with the floor set above the seeds' measured scatter
. /home/nathan/Source/out-1326s5/env.sh
cd $O; mkdir -p walk5b
echo "stage 2a start $(date -u '+%F %T')"
$PY -u $W/hp/fourth_low_walk.py walk5b --states "$O/again2/D4[5-9].npz,$O/walk5b/D*.npz" --sol 5 --to 40 --h 1 --threads 4 \
  --floor 1e-7 --scatter 1e-8 --up 1e-8 --down 1e-7 --allow_unraw >> walk5b.log 2>&1
echo "walk exit $? $(date -u '+%F %T')"
