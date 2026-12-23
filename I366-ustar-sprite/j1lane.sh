#!/bin/zsh
cd ~/w366x/solver/proof
for u in "$@"; do
  nice -n 10 ~/venv/bin/python b1_ustar_table.py consts --real --rp=0.142 --ustar=$u --L0=79 --json=$HOME/out366x/consts/b5_real_u$u.json > $HOME/out366x/consts/real_u$u.log 2>&1
  nice -n 10 ~/venv/bin/python n0_inner.py --M=1 --ustar=$u --out=$HOME/out366x/inner/inner_M1_u$u.json > $HOME/out366x/inner/inner_u$u.log 2>&1
  while [ ! -f $HOME/out366x/lab/labelflow_u$u.json ]; do sleep 5; done
  nice -n 10 ~/venv/bin/python b1_ustar_table.py j1 --ustar=$u --rp=0.142 --label=$HOME/out366x/lab/labelflow_u$u.json --b5=$HOME/out366x/consts/b5_real_u$u.json --z1file=$HOME/out366x/inner/inner_M1_u$u.json > $HOME/out366x/j1/j1_u$u.log 2>&1
  echo "j1 u=$u exit $?" >> $HOME/out366x/j1/done.txt
done
