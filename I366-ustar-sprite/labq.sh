#!/bin/zsh
cd ~/w366x/solver/proof
for u in "$@"; do
  nice -n 10 ~/venv/bin/python b5_labelflow.py --ustar=$u --z1=0.0005 --dU=6 --box=1.2e-9 --rp=0.142 --json=$HOME/out366x/lab/labelflow_u$u.json > $HOME/out366x/lab/labelflow_u$u.log 2>&1
  echo "labelflow u=$u exit $?" >> $HOME/out366x/lab/done.txt
done
