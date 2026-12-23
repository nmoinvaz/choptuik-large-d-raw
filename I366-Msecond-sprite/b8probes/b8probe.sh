#!/bin/bash
# usage: b8probe.sh L zb kappa1 dref_F
cd ~/w366n/solver/proof
L=$1; ZB=$2; K=$3; DF=${4:-3000}
OUT=$HOME/out366n/p3
nice -n 10 ~/venv/bin/python b8m_scan.py 4 $L --d0=1e7 --rA=2e-6 --rW=2e-6 --kappa1=$K --log=$OUT/b8scan_L${L}_zb${ZB}.json > $OUT/b8scan_L${L}_zb${ZB}.log 2>&1
echo "scan exit $?" >> $OUT/b8scan_L${L}_zb${ZB}.log
nice -n 10 ~/venv/bin/python b1_ustar_table.py h8 --dref=1,$DF,10,20 4 $L --log=$OUT/b8scan_L${L}_zb${ZB}.json --d0=1e7 --rA=2e-6 --rW=2e-6 --kappa1=$K > $OUT/h8_L${L}_zb${ZB}.log 2>&1
echo "h8 exit $?" >> $OUT/h8_L${L}_zb${ZB}.log
