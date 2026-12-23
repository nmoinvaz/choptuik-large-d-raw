#!/bin/zsh
cd ~/w364w/solver/proof
for m in sign dropP cells c003; do
  ( ulimit -v 4500000; nice -n 10 ~/venv/bin/python j1_h2_second.py check --M=3 --actual=/home/sprite/out364w/inner_M3.json --bridge --mutate=$m > ~/out364w/chk2_M3_$m.log 2>&1; echo "M=3 mutate=$m exit $?" >> ~/out364w/chk2_M3_summary.txt )
done
