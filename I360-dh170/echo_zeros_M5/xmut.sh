#!/bin/bash
. /home/nathan/Source/out-360s5/env.sh
P=$(cat $OUT/p_cross.txt)
date -u
$PY certify_M.py crosscheck 5 --p=$P --mutate; echo "crosscheck mutate rc $?"
date -u
