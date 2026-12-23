#!/bin/zsh
# usage: flowcmd.sh <name> <extra args...>   (chain C flow, K_f box)
name=$1; shift
cd ~/w366v/solver/proof
nice -n 10 ~/venv/bin/python b5_flow.py --cont --rp=0.141 --L0=79 --r1=0.008695 --ustar=0.00919681 --dU=4 --boxre=1.2e-9 --boxim=1.2e-9 \
  --b5=b5_bounds_k0.3_Z0.0092_rp0.141.json --h8log=b8m_h8_K4_L73.89_d0_1e7_zb0.0092.json \
  --b5p=$HOME/out366v/rec/b5p_$name.json --json=$HOME/out366v/rec/flow_$name.json "$@"
