#!/bin/bash
# run_hier.sh name K N prec nz rho
source ~/venv/bin/activate
cd ~/wac22c/solver/harmony/brownian
echo $$ > ~/outac22c/pids/$1.pid
date -u '+start %H:%M:%S' > ~/outac22c/hier/$1.log
nice -n 10 timeout 1200 python large_d_hierarchy.py $2 $3 $4 $5 $6 --out=$HOME/outac22c/hier/$1.csv >> ~/outac22c/hier/$1.log 2>&1
echo "exit $?" >> ~/outac22c/hier/$1.log
date -u '+end %H:%M:%S' >> ~/outac22c/hier/$1.log
