#!/bin/sh
# chain.sh THREADS TO... : walk3 down to each D of TO in turn, so that each is a point; stops at the first walk that fails
cd /Users/nathan/Source/out-1328s4
n=$1; shift
for to in "$@"; do
  ./walk.sh walk3.log walk3 --states "$PWD/again/D4[567].npz,$PWD/own32/D*.npz,$PWD/walk2/D41.75.npz,$PWD/walk3/D*.npz" --to $to --h 1 --threads $n --allow_unraw
  tail -1 walk3.log | grep -q '^exit 0' || break
done
echo "chain done $(date -u +%H:%M)" >> walk3.log
