#!/bin/zsh
source ~/venv/bin/activate
cd ~/wac30/solver/harmony/larson_penston
R=~/outac30/raw
for w in "0.7587 0.7687" "0.9737 0.9837" "1.0837 1.0987"; do
  set -- ${=w}
  nice -n 10 python3 sonic_scan.py deep --points $R/s1d/points_all.jsonl --window H $1 $2 -3 --out $R/s1d/deepJ.jsonl >> $R/s1d/deepJ.log 2>&1
done
