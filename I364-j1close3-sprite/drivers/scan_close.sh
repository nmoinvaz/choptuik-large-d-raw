#!/bin/bash
# close at ln n = L (constants of L0 = L), both pads, three u*; J-arc record: the L0 = 20 one, unscaled
L=$1
cd ~/w364x/solver/proof
R=~/raw364x/I364-j1close3-sprite
S=$R/scan/L$L
for pad in 1e-12 5e-8; do
  ~/venv/bin/python j1_close_M3.py close --L0=$L --lnn=$L --pad=$pad --seg=$S/seg_0.0045.json,$S/seg_0.0072.json,$S/seg_0.00855.json \
    --flows=$R/flow/flow_0.0045.json,$R/flow/flow_0.0072.json,$R/flow/flow_0.00855.json --eps=$R/flow/eps.json --inputs=$S/inputs.json \
    --h2=$S/bridge.json --peak=$S/peak.json --jarc=b8m3_lcj_arc_M3_L20.json --out=$S/close_pad$pad.json > $S/close_pad$pad.log 2>&1
  echo "L0 $L pad $pad exit $?"; tail -6 $S/close_pad$pad.log | cut -c1-210
done
