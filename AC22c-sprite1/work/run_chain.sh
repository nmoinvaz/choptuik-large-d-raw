#!/bin/bash
# run_chain.sh name j_lo j_hi : new odd nodes of the c = 0.05, r = 0.04, M = 128 circle (step 2), seeded from the even neighbour
source ~/venv/bin/activate
cd ~/wac22c/solver/harmony/brownian
echo $$ > ~/outac22c/pids/$1.pid
date -u '+start %H:%M:%S' > ~/outac22c/logs/$1.log
nice -n 10 timeout 1200 python sweep_cnode.py 160 0.05 0.04 128 ~/outac22c/cc/$1.jsonl $2:$3 40 0.5 1.0 ~/outac22c/cc/c050_seed_j$2.jsonl 2 >> ~/outac22c/logs/$1.log 2>&1
echo "exit $?" >> ~/outac22c/logs/$1.log
date -u '+end %H:%M:%S' >> ~/outac22c/logs/$1.log
