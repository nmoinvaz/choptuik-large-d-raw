#!/bin/bash
# stage 1: the fifth again on its own quotients at D 49 to 45 (M 32, kf 13, kc 330, ks 500), then the walk to D 43
. /home/nathan/Source/out-1326s5/env.sh
cd $O; mkdir -p walk5
I=$O/in
echo "stage 1 start $(date -u '+%F %T')"
scripts/again.sh 49 $I/fifth_n/D49.npz 1 &
scripts/again.sh 48 $I/fifth_n/D48.npz 1 &
scripts/again.sh 47 $I/own_5/D47.npz 1 &
scripts/again.sh 46 $I/own_5/D46.npz 1 &
wait
scripts/again.sh 45 $I/own_5/D45.npz 4
$PY -u $W/hp/fourth_low_walk.py walk5 --states "$O/again/D4[5-9].npz" --sol 5 --to 43 --h 1 --threads 4 --allow_unraw > walk5.log 2>&1
echo "walk exit $? $(date -u '+%F %T')"
echo "stage 1 end $(date -u '+%F %T')"
