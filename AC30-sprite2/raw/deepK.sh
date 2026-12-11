#!/bin/zsh
source ~/venv/bin/activate
cd ~/wac30/solver/harmony/larson_penston
R=~/outac30/raw
nice -n 10 python3 sonic_scan.py deep --points $R/s1d/points_all.jsonl --window H $1 $2 -3 --out $R/s1d/deepK.jsonl >> $R/s1d/deepK.log 2>&1
