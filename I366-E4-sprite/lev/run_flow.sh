#!/usr/bin/env bash
# usage: run_flow.sh NAME EXTRA...   (cd solver/proof)
O=$HOME/out366p/lev; C=$HOME/out366p/chain_e4; H=$HOME/out366p/h8_E4.json
n=$1; shift
cd $HOME/w366p/solver/proof
ulimit -v 4500000
exec nice -n 10 $HOME/venv/bin/python b1_ustar_E4_levers.py flow --cells=$O/cells_E4.json --rp=0.139 --ustar=0.01359556 --r1=0.00888 --L0=63.7 --b5=$C/b5_path.json --h8=$H --rvflow=$C/rv_flow.json --rvT=$C/rv_T.json "$@" --json=$O/flow_$n.json --chain=$O/flowchain_$n.json > $O/flow_$n.log 2>&1
