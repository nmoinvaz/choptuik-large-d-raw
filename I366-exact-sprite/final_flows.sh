#!/bin/zsh
# usage: final_flows.sh <tag> <u> <r1> <zb-tag> <rp> <L0> <boxre> <boxim> <b5json> <h8out> <b5p>
cd ~/w366t/solver/proof
O=$HOME/out366t
tag=$1; u=$2; r1=$3; rp=$5; L0=$6; bre=$7; bim=$8; b5=$9; h8=${10}; b5p=${11}
nice -n 10 ~/venv/bin/python b5_flow.py --cont --rp=$rp --L0=$L0 --r1=$r1 --ustar=$u --dU=4 --node=0.1 --nodearc=0.002 --boxre=$bre --boxim=$bim --b5=$b5 --h8log=$h8 --b5p=$b5p --json=$O/final_flow_$tag.json > $O/final_flow_$tag.log 2>&1; echo "exit $?" >> $O/final_flow_$tag.log
