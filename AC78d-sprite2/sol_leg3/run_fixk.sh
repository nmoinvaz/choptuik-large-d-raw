#!/bin/bash
# fixed-k solution on leg 3 (slope root 1): run_fixk.sh K BITS
source VENV/bin/activate
export FCS_RAW=RAW FCS_EC_DIR=SPRITE_OUT/ecrecs FCS_EC_FILES=leg3d,leg3e,leg3f,leg3h,leg3i_512,leg3j ECROOT=1 ECZA=0.003 ECPREC=$2 ECHMIN=${3:-2e-4}
cd CHECKOUT/solver/matter
nice -n 10 python3 fluid_css_ec_fixk.py SPRITE_OUT/sol_leg3/b$2 $1 > SPRITE_OUT/sol_leg3/fixk_$1_$2.log 2>&1
echo "exit $?" >> SPRITE_OUT/sol_leg3/fixk_$1_$2.log
