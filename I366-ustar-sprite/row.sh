#!/bin/zsh
# usage: row.sh u rp c   -> flow and label (unchecked) for one row of the step-1 table
u=$1; rp=$2; c=$3
cd ~/w366x/solver/proof
O=$HOME/out366x/rows; mkdir -p $O
nice -n 10 ~/venv/bin/python b5_path_review.py flow --ustar=$u --rp=$rp --c=$c --L0=79 --b5=$HOME/out366x/consts/b5_path_u$u.json --start=$HOME/out366x/rec/b5_bounds_k0.3_Z0.0020936_L79_Kf_rp0.142.json --json=$O/flow_u$u.json --chain=$O/flowchain_u$u.json > $O/flow_u$u.log 2>&1
echo "flow u=$u exit $?" >> $O/done.txt
