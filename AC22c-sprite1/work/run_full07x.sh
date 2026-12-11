#!/bin/bash
# run_full07x.sh name j_lo j_hi prec N xmfac : as run_full07.sh with the match point at xmfac sqrt|D|
source ~/venv/bin/activate
cd ~/wac22c/solver/harmony/brownian
echo $$ > ~/outac22c/pids/$1.pid
date -u '+start %H:%M:%S' > ~/outac22c/logs/$1.log
nice -n 10 timeout 1200 python sweep_cnode.py $4 0.07 0.06 128 ~/outac22c/cc/$1.jsonl $2:$3 $5 0.5 $6 ~/outac22c/cc/c070_r060_M128_seed_all.jsonl >> ~/outac22c/logs/$1.log 2>&1
echo "exit $?" >> ~/outac22c/logs/$1.log
date -u '+end %H:%M:%S' >> ~/outac22c/logs/$1.log
