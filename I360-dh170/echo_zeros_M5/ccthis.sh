#!/bin/bash
source /home/nathan/Source/out-360s5/env.sh
cd /home/nathan/Source/out-360s5
n=$1; shift
timeout 5400 $PY cc_this.py "$@" $n >> cc/this_$n.json 2>> cc/this_$n.err; echo "this $n rc $?" >> cc/rc_mp.log
