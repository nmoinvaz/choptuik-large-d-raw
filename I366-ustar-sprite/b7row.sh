#!/bin/zsh
# usage: b7row.sh u rp -> b5_jump (K_f and box flows) and b7_ift for a row, waiting for the inputs
cd ~/w366x/solver/proof
for u in "$@"; do
  for f in rows/labelchain_u$u.json rows/flowchain_u$u.json rows/flowboxchain_u$u.json adj/b7_adjoint_u$u.json; do
    while [ ! -f $HOME/out366x/$f ]; do sleep 5; done
  done
  sleep 3
  J=$HOME/out366x/jump
  H8=${H8:-b8m_h8_K4_L73.89_d0_1e7_zb0.0092.json}
  nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=$HOME/out366x/consts/b5_path_u$u.json --label=$HOME/out366x/rows/labelchain_u$u.json --ustar=$u --h8log=$H8 --flow=$HOME/out366x/rows/flowchain_u$u.json --json=$J/jump_Kf_u$u.json > $J/jump_Kf_u$u.log 2>&1
  nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=$HOME/out366x/consts/b5_path_u$u.json --label=$HOME/out366x/rows/labelchain_u$u.json --ustar=$u --h8log=$H8 --flow=$HOME/out366x/rows/flowboxchain_u$u.json --json=$J/jump_box_u$u.json > $J/jump_box_u$u.log 2>&1
  nice -n 10 ~/venv/bin/python b7_ift.py --rp=0.142 --adj=$HOME/out366x/adj/b7_adjoint_u$u.json --label=$HOME/out366x/rows/labelchain_u$u.json --jump=$J/jump_Kf_u$u.json --ce_deriv=$J/jump_box_u$u.json --step=5 --json=$J/ift_u$u.json > $J/ift_u$u.log 2>&1
  echo "b7 u=$u exit $? $(tail -1 $J/ift_u$u.log | cut -c1-200)" >> $J/done.txt
done
