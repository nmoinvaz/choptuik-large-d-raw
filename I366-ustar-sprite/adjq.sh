#!/bin/zsh
cd ~/w366x/solver/proof
for spec in "$@"; do
  u=${spec%%:*}; xi=${spec##*:}
  nice -n 10 ~/venv/bin/python b7_adjoint.py adjoint --box=b7_box.json --xil=$xi --out=$HOME/out366x/adj/b7_adjoint_u$u.json > $HOME/out366x/adj/adj_u$u.log 2>&1
  echo "adjoint u=$u xi=$xi exit $?" >> $HOME/out366x/adj/done.txt
done
