#!/bin/bash
# leg 3 on from the last record of leg3h (k = 0.0840753), hmin 1e-10 (the sonic series radius is about 1e-7 now), 512 bits
source VENV/bin/activate
export FCS_RAW=RAW ECPREC=512 ECZA=0.003 ECHMIN=1e-10 ECROOT=1 ECDIR=1 ECH=1e-11 ECPAR=3
cd SPRITE_OUT/cont
read K Y R0 < last_h.txt
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_ec_cont.py SPRITE_OUT/cont/leg3i.jsonl $K $Y $R0 0.095 0.002 > leg3i.log 2>&1
echo "exit $?" >> leg3i.log
