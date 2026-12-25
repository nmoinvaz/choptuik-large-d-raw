#!/bin/sh
# queue_d30b.sh Q30PID SEEDPID : after the D 30 lift and the D 35 seed test, the RT map and solve at D 30 and the D 30 solve with p1 held to 33
cd /Users/nathan/Source/out-1328s4 || exit 1
wait-arriba pid "$1" --timeout 6h
wait-arriba pid "$2" --timeout 6h
grep -q '^D 30 exit 0' lift48.log || { echo "no D 30 lift"; exit 1; }
./rtmap.sh 30 2 > rt/D30.log 2>&1 &
/Users/nathan/Source/venv-1328s4/bin/python diag/quot_top.py lift48/D30.quot.json top33/D30.quot.json && ./top33.sh 30 >> top33.log 2>&1
wait
echo "queue_d30b done $(date -u +%H:%M)"
