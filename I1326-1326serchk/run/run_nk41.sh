#!/bin/sh
# my steps from M 33 to M 41, each after the ladder has finished that solution
O=/Users/nathan/Source/out-1326serchk
for n in 6 7 8 9 10 11; do
    wait-arriba log --existing -p "^(done|failed) $n( |\$)" --timeout 90m $O/ladder2.log >/dev/null || { echo "no ladder for $n"; continue; }
    [ -s $O/lad/n${n}_M33.txt ] || { echo "no M33 state for $n"; continue; }
    $O/run_nk.sh 33 41 $n
    echo "at $(date -u +%H:%M)"
done
