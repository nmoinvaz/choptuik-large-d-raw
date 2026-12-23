#!/bin/zsh
# usage: b8k.sh L0 zb... : B8's scan and (H8) with the right kappa1, delta_ref (1, 3000, 10, 20); clean json of the last line
L0=$1; shift
cd ~/w366x/solver/proof
for zb in "$@"; do
  k1=$(~/venv/bin/python -c "import math;print(f'{$zb*math.cos(0.3)*$L0:.7f}')")
  nice -n 10 ~/venv/bin/python b8m_scan.py 4 $L0 --d0=1e7 --rA=2e-6 --rW=2e-6 --kappa1=$k1 --log=$HOME/out366x/b8/scan_L${L0}_zb$zb.json > $HOME/out366x/b8/scan_L${L0}_zb$zb.out 2>&1
  nice -n 10 ~/venv/bin/python b1_ustar_table.py h8 --dref=1,3000,10,20 4 $L0 --log=$HOME/out366x/b8/scan_L${L0}_zb$zb.json --d0=1e7 --rA=2e-6 --rW=2e-6 --kappa1=$k1 > $HOME/out366x/b8/h8k_L${L0}_zb$zb.txt 2>&1
  echo "h8k L0=$L0 zb=$zb exit $?" >> $HOME/out366x/b8/h8kdone.txt
  tail -n 1 $HOME/out366x/b8/h8k_L${L0}_zb$zb.txt > $HOME/out366x/b8/h8k_L${L0}_zb$zb.clean.json
done
