#!/bin/zsh
cd ~/w366x/solver/proof
L0=$1; shift
for zb in "$@"; do
  k1=$(~/venv/bin/python -c "import math;print(f'{$zb*math.cos(0.3)*$L0:.7f}')")
  nice -n 10 ~/venv/bin/python b8m_scan.py 4 $L0 --d0=1e7 --rA=2e-6 --rW=2e-6 --kappa1=$k1 --log=$HOME/out366x/b8/scan_L${L0}_zb$zb.json > $HOME/out366x/b8/scan_L${L0}_zb$zb.out 2>&1
  echo "L0=$L0 zb=$zb k1=$k1 exit=$? $(tail -c 300 $HOME/out366x/b8/scan_L${L0}_zb$zb.out | grep -o '"fail": "[^"]*"\|"closes": [0-9.]*' | tr '\n' ' ')"
done
