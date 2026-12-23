#!/bin/zsh
# usage: labrow.sh u rp  -> b5_path_review label (unchecked) for one row, using the b5_labelflow record at u (coef sups)
u=$1; rp=$2
cd ~/w366x/solver/proof
O=$HOME/out366x/rows; mkdir -p $O
nice -n 10 ~/venv/bin/python b5_path_review.py label --ustar=$u --rp=$rp --h=4 --numax=13 --labrec=$HOME/out366x/lab/labelflow_u$u.json --json=$O/label_u$u.json --chain=$O/labelchain_u$u.json > $O/label_u$u.log 2>&1
echo "label u=$u exit $?" >> $O/done.txt
