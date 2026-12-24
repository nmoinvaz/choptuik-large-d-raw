#!/bin/bash
# crosscheck at p^ with A moved by 1e-3 (a point near, not at, the zero), then its mutation; waits for F3
. /home/nathan/Source/out-360s5/env.sh
wait-arriba unit i360s5-F3 --timeout 36000
P=$(cat $OUT/p_cross.txt)
date -u
$PY certify_M.py crosscheck 5 --p=$P; echo "crosscheck rc $?"
date -u
$PY certify_M.py crosscheck 5 --p=$P --mutate; echo "crosscheck mutate rc $?"
date -u
