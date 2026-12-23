#!/bin/zsh
cd ~/w364w/solver/proof
for m in none sign dropP cells c003; do
  if [ $m = none ]; then MU=""; else MU="--mutate=$m"; fi
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python j1_h2_second.py check --M=3 --actual=/home/sprite/out364w/inner_M3.json --bridge $MU > ~/out364w/chk_M3_$m.log 2>&1; echo "M=3 mutate=$m exit $?" >> ~/out364w/chk_M3_summary.txt )
done
