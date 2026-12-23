#!/usr/bin/env bash
# run_full.sh <dir> <start dir> : the full leg of lemma 6a(7), capd_flow c1, order 24, tol 1e-20, 128 bits
set -u
O=/home/nathan/Source/out-360q
d=$1
mkdir -p $O/$d
t0=$(date +%s)
CAPD_FLOW_PROGRESS=1 timeout ${CAP:-50000} $HOME/capd_i360/bin/capd_flow 7 c1 $O/$2/c1.txt $O/full/path.txt --num=mp --prec=128 \
  --order=24 --tol=1e-20 --kv=0.125 --kc=128 --save=$O/$d/s --last=$O/$d/last.set > $O/$d/run.log 2> $O/$d/run.err
echo "EXIT $? wall $(( $(date +%s) - t0 )) s" >> $O/$d/run.log
