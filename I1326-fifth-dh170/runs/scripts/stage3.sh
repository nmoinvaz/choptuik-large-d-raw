#!/bin/bash
# stage 3: the 32-point walk on from D 35 to D 30 in one-D segments; after each, the series check (center rows, kc 330 to 420,
# first node 0.15, and the horizon rows) of the lowest state at its own D and at the next D; a failure stops the stage
. /home/nathan/Source/out-1326s5/env.sh
cd $O
echo "stage 3 start $(date -u '+%F %T')"
for to in 34 33 32 31 30; do
  $PY -u $W/hp/fourth_low_walk.py walk5b --states "$O/walk5b/D34*.npz,$O/walk5b/D35.npz,$O/walk5b/D36.npz,$O/walk5b/D36.75.npz,$O/walk5b/D37.5.npz,$O/walk5b/D38.npz,$O/walk5b/D38.5.npz,$O/walk5b/D39.npz,$O/walk5b/D39.5.npz,$O/walk5b/D4*.npz,$O/again2/D4[5-9].npz" --sol 5 --to $to --h 0.5 --hmax 1 --threads 2 \
    --floor 2e-6 --scatter 1e-8 --up 1e-8 --down 1e-7 --allow_unraw >> walk5b.log 2>&1
  rc=$?
  echo "walk to $to exit $rc $(date -u '+%F %T')"
  [ $rc = 0 ] || exit $rc
  f=$(ls walk5b/D*.npz | grep -vE '_|failed|points' | sed 's/.*\/D\([0-9.]*\)\.npz/\1 &/' | sort -n | head -1 | cut -d' ' -f2)
  nxt=$((to - 1))
  for d in "" "--D $nxt"; do
    nice -n 15 $PY -u chk/hp/horizon_ks_check.py $f --kc2=420 $d > chk/last.json 2>&1; rc=$?
    echo "check $f $d exit $rc: $(grep -E '^\{' chk/last.json | tail -1)"
    echo "{\"file\": \"$f\", \"next\": \"$d\", \"exit\": $rc, \"check\": $(grep -E '^\{' chk/last.json | tail -1 | grep . || echo null)}" >> chk/ks_all.jsonl
    [ $rc = 0 ] || { echo "series check failed at $f $d"; exit 3; }
  done
done
echo "stage 3 end $(date -u '+%F %T')"
