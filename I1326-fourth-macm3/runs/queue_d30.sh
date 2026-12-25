#!/bin/sh
# queue_d30.sh Q30PID Q32PID : after the D 30 lift, the RT map and solve at D 30; after the D 32 lift too, the D 30 solve with p1 held to 33
cd /Users/nathan/Source/out-1328s4 || exit 1
wait-arriba pid "$1" --timeout 6h
grep -q '^D 30 exit 0' lift48.log || { echo "no D 30 lift"; exit 1; }
./rtmap.sh 30 2 > rt/D30.log 2>&1 &
wait-arriba pid "$2" --timeout 6h
/Users/nathan/Source/venv-1328s4/bin/python diag/quot_top.py lift48/D30.quot.json top33/D30.quot.json && ./top33.sh 30 >> top33.log 2>&1
wait
echo "queue_d30 done $(date -u +%H:%M)"
