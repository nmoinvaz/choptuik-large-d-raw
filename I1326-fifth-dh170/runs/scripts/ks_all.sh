#!/bin/bash
# horizon_ks_check.py --kc2=420 on every state that gives a table row, lowest D first: out chk/ks_all.jsonl
. /home/nathan/Source/out-1326s5/env.sh
cd $O/chk
echo "control (first node 0.25 must exit 1):"
nice -n 15 $PY -u hp/horizon_ks_check.py $O/walk5b/D35.npz --kc2=420 --first-node 0.25 > control.json 2>&1; echo "control exit $?"
: > ks_all.jsonl
for f in $(ls $O/walk5b/D*.npz $O/again2/D4*.npz $O/in/grid_5/D46.npz | grep -vE '_|failed|points' | sed 's/.*\/D\([0-9.]*\)\.npz/\1 &/' | sort -n | cut -d' ' -f2); do
  nice -n 15 $PY -u hp/horizon_ks_check.py $f --kc2=420 > one.json 2>&1; rc=$?
  echo "{\"file\": \"${f#$O/}\", \"exit\": $rc, \"check\": $(tail -1 one.json | grep -E '^\{' || echo null)}" >> ks_all.jsonl
done
echo "ks_all done $(date -u +%H:%M)"
