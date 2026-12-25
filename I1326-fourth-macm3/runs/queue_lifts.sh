#!/bin/sh
# queue_lifts.sh D BUILDPID THREADS : waits for the RT build and for the walk's point at D, then lifts it to 48 points
cd /Users/nathan/Source/out-1328s4 || exit 1
wait-arriba pid "$2" --timeout 3h
wait-arriba log walk3.log --pattern "^D $1 step [0-9.]+: PASS" --existing --while-pid 88949 --timeout 3h
grep -q "^D $1 step [0-9.]*: PASS" walk3.log && ./lift.sh "$1" "$PWD/walk3/D$1.npz" "$3" >> lift48.log 2>&1
echo "queue D $1 done $(date -u +%H:%M)"
