#!/bin/bash
# leg 3 past k = 0.0783: from the last stored record, hmin lowered, 4 worker processes for the Jacobian columns
source VENV/bin/activate
export FCS_RAW=RAW ECPREC=512 ECZA=0.003 ECHMIN=2e-6 ECSWITCHY=1.1234 ECDIR=1 ECH=1e-11 ECPAR=3
cd SPRITE_OUT/cont
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_ec_cont.py SPRITE_OUT/cont/leg3g.jsonl 0.078289095170638640884 1.1290849430452025384 1794.827161477031 0.095 0.004 > leg3g.log 2>&1
echo "exit $?" >> leg3g.log
