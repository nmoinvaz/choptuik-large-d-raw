#!/bin/zsh
# the polydisc-box flow (for the Cauchy derivative of C_E) of the rows given as u:rp:c
cd ~/w366x/solver/proof
O=$HOME/out366x/rows; mkdir -p $O
for spec in "$@"; do
  u=${spec%%:*}; rest=${spec#*:}; rp=${rest%%:*}; c=${rest##*:}
  nice -n 10 ~/venv/bin/python b5_path_review.py flow --ustar=$u --rp=$rp --c=$c --L0=79 --box=1.01e-6,1e-6 --b5=$HOME/out366x/consts/b5_path_u$u.json --start=$HOME/out366x/rec/b5_bounds_k0.3_Z0.0020936_L79_box_rp0.142.json --json=$O/flowbox_u$u.json --chain=$O/flowboxchain_u$u.json > $O/flowbox_u$u.log 2>&1
  echo "flowbox u=$u exit $?" >> $O/done.txt
done
