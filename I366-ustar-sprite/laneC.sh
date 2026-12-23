#!/bin/zsh
cd ~/w366x/solver/proof
# default-path controls: the stored record again
nice -n 10 ~/venv/bin/python b5_path_review.py flow --json=$HOME/out366x/ctl/flow_default.json --chain=$HOME/out366x/ctl/flowchain_default.json > $HOME/out366x/ctl/flow_default.log 2>&1
echo "flow default exit $?" >> $HOME/out366x/ctl/done.txt
nice -n 10 ~/venv/bin/python b5_path_review.py domain > $HOME/out366x/ctl/domain_default.log 2>&1
echo "domain default exit $?" >> $HOME/out366x/ctl/done.txt
