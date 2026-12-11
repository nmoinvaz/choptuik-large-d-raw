#!/bin/bash
# leg 3 on from the last good record of leg3g (k = 0.0806095), the slope root fixed to 1 (ECROOT), hmin 2e-6, 3 workers + the caller
source VENV/bin/activate
export FCS_RAW=RAW ECPREC=512 ECZA=0.003 ECHMIN=2e-6 ECROOT=1 ECDIR=1 ECH=1e-11 ECPAR=3
cd SPRITE_OUT/cont
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_ec_cont.py SPRITE_OUT/cont/leg3h.jsonl 0.080609486294419149619 1.1239669292206299360 1760.7066254637205 0.095 0.004 > leg3h.log 2>&1
echo "exit $?" >> leg3h.log
