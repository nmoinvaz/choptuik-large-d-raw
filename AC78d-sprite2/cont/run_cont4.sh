#!/bin/bash
# leg 3 on from the last record of leg3i_512 (k = 0.0844289), 1024 bits, hmin 1e-12
source VENV/bin/activate
export FCS_RAW=RAW ECPREC=1024 ECZA=0.003 ECHMIN=1e-12 ECROOT=1 ECDIR=1 ECH=1e-11 ECPAR=3
cd SPRITE_OUT/cont
read K Y R0 < last_i.txt
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_ec_cont.py SPRITE_OUT/cont/leg3j.jsonl $K $Y $R0 0.095 0.002 > leg3j.log 2>&1
echo "exit $?" >> leg3j.log
