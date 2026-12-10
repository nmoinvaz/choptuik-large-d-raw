#!/bin/bash
# chain2.sh: after chain.sh ends, D 3.35 M 320 with the node at 0.95
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
cd $O
while pgrep -f "tools/chain.sh" > /dev/null; do sleep 30; done
bash tools/n_point.sh D3.35_M320_n95 320 $O/inputs/lift1231_D3.3500_M256.npz lift1231r 2800 --kc=100 --ks=600 --nodes=0.0025,0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95 --renode_h=0.001
echo chain2 done >> logs/points.exit
