#!/usr/bin/env bash
# usage: run_split.sh TAG  (b5_path_TAG.json: one constant divided by 1000; plain b5_path_review.py flow, K_f box)
O=$HOME/out366p/lev; C=$HOME/out366p/chain_e4; H=$HOME/out366p/h8_E4.json
cd $HOME/w366p/solver/proof; ulimit -v 4500000
exec nice -n 10 $HOME/venv/bin/python b5_path_review.py flow --rp=0.139 --ustar=0.01359556 --r1=0.00888 --L0=63.7 --b5=$O/b5_path_$1.json --start=$C/b5_start_Kf.json --h8=$H --rvflow=$C/rv_flow.json --rvT=$C/rv_T.json --json=$O/flow_split_$1.json --chain=$O/flowchain_split_$1.json > $O/flow_split_$1.log 2>&1
