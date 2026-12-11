#!/bin/bash
# the root-0 curve from the record found by the accidental jump (k = 0.0838338, y = 1.1152456, R0 = 1757.9072), going on in k and down in R0
source VENV/bin/activate
export FCS_RAW=RAW ECPREC=512 ECZA=0.003 ECHMIN=1e-8 ECROOT=0 ECDIR=1 ECH=1e-11 ECPAR=3
cd SPRITE_OUT/cont
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_ec_cont.py SPRITE_OUT/cont/root0a.jsonl 0.083833793989364510702 1.1152455637982911943 1757.9071899664943 0.0860 0.004 > root0a.log 2>&1
echo "exit $?" >> root0a.log
