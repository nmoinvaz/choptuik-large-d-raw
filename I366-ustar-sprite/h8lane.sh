#!/bin/zsh
cd ~/w366x/solver/proof
for spec in "$@"; do
  L0=${spec%%:*}; zb=${spec##*:}
  nice -n 10 ~/venv/bin/python b8m_h8.py 4 $L0 --log=$HOME/out366x/b8/scan_L${L0}_zb$zb.json --d0=1e7 --rA=2e-6 --rW=2e-6 > $HOME/out366x/b8/h8_L${L0}_zb$zb.json 2> $HOME/out366x/b8/h8_L${L0}_zb$zb.err
  echo "h8 L0=$L0 zb=$zb exit $?" >> $HOME/out366x/b8/h8done.txt
done
