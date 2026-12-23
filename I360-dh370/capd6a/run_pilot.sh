#!/usr/bin/env bash
# run_pilot.sh <name> <order> <tol> : the pilot leg 0.15 -> 0.14 of lemma 6a(7), capd_flow c1 at 128 bits
set -u
O=/home/nathan/Source/out-360q
name=$1
t0=$(date +%s)
CAPD_FLOW_PROGRESS=1 timeout ${CAP:-7200} $HOME/capd_i360/bin/capd_flow 7 c1 $O/m7/c1.txt $O/pilot/path.txt --num=mp --prec=128 \
  --order=$2 --tol=$3 --kv=0.125 --kc=128 ${MUT:+--mutate=$MUT} > $O/pilot/$name.log 2> $O/pilot/$name.err
echo "EXIT $? wall $(( $(date +%s) - t0 )) s" >> $O/pilot/$name.log
