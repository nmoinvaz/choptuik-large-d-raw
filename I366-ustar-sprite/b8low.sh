#!/bin/zsh
# usage: b8low.sh L0 : B8's scan and (H8) at ln n0 = L0 for rho_max = 0.0092 and 0.0089, delta_ref widened to (1, 2000, 10, 20); clean json of the last line
L0=$1
cd ~/w366x/solver/proof
for zb in 0.0092 0.0089; do
  ~/out366x/b8scan.sh $L0 $zb >> $HOME/out366x/b8/sumlow2.txt 2>&1
  nice -n 10 ~/venv/bin/python b1_ustar_table.py h8 --dref=1,2000,10,20 4 $L0 --log=$HOME/out366x/b8/scan_L${L0}_zb$zb.json --d0=1e7 --rA=2e-6 --rW=2e-6 > $HOME/out366x/b8/h8_L${L0}_zb$zb.txt 2> $HOME/out366x/b8/h8_L${L0}_zb$zb.err
  echo "h8 L0=$L0 zb=$zb exit $?" >> $HOME/out366x/b8/h8done2.txt
  tail -n 1 $HOME/out366x/b8/h8_L${L0}_zb$zb.txt > $HOME/out366x/b8/h8_L${L0}_zb$zb.clean.json
done
