#!/bin/bash
# stage 1b: a second pass of the again-solves, each D from its own first-pass state (own quotients), then the walk to D 43
. /home/nathan/Source/out-1326s5/env.sh
cd $O; mkdir -p walk5b
echo "stage 1b start $(date -u '+%F %T')"
for D in 49 48 47 46; do scripts/again.sh $D $O/again/D$D.npz 1 again2 & done
wait
scripts/again.sh 45 $O/again/D45.npz 4 again2
$PY scripts/smooth.py 'again2/D4[5-9].npz.jsonl'
$PY -u $W/hp/fourth_low_walk.py walk5b --states "$O/again2/D4[5-9].npz" --sol 5 --to 43 --h 1 --threads 4 --allow_unraw > walk5b.log 2>&1
echo "walk exit $? $(date -u '+%F %T')"
echo "stage 1b end $(date -u '+%F %T')"
