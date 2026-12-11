#!/bin/bash
# the stored Hunter B solution at k = 0.1 (root 0), continued DOWN in k: does it reach the root-0 record of item 9 (k = 0.0838338, y = 1.11524556, R0 = 1757.9072)?
source VENV/bin/activate
export FCS_RAW=RAW ECPREC=512 ECZA=0.003 ECHMIN=1e-8 ECROOT=0 ECDIR=-1 ECH=1e-11 ECPAR=2
cd SPRITE_OUT/cont
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_ec_cont.py SPRITE_OUT/cont/bdown.jsonl 0.1 1.11620140539150330830540567579 911.701541078855366434665323644 0.0836 0.05 > bdown.log 2>&1
echo "exit $?" >> bdown.log
