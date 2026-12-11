#!/bin/bash
source VENV/bin/activate
export FCS_RAW=RAW ECROOT=1
cd SPRITE_OUT/stall
F=CHECKOUT/solver/matter/fluid_css_b_stall.py
ECSWITCHY=1.1234 nice -n 10 python3 $F reach RAW/AC78c-sprite2/hB_cont/leg3f.jsonl --s=0,3e-5,7e-5,1e-4,3e-4,1e-3 > S0_default.txt 2>&1
echo "S0 default exit $?" >> s0_exit.txt
ECSWITCHY=1.1234 nice -n 10 python3 $F reach RAW/AC78c-sprite2/hB_cont/leg3f.jsonl --s=0,3e-5,7e-5,1e-4,3e-4,1e-3,3e-3 --hmin=2e-6 > S0_hmin2e-6.txt 2>&1
echo "S0 hmin2e-6 exit $?" >> s0_exit.txt
ECSWITCHY=1.1234 nice -n 10 python3 $F smax RAW/AC78c-sprite2/hB_cont/leg3f.jsonl --smax0=1.6e-3 --nbis=0 > S1b_default.txt 2>&1
echo "S1b default exit $?" >> s0_exit.txt
# the end of the branch: last record of leg3j (k = 0.0847297, eps = -2.7e-9): s_reach at 512/1024 bits and three hmin
nice -n 10 python3 $F reachmax SPRITE_OUT/cont/leg3j.jsonl --bits=1024 --hmin=1e-12 > END_1024_hmin1e-12.txt 2>&1
echo "END 1024 1e-12 exit $?" >> s0_exit.txt
nice -n 10 python3 $F reachmax SPRITE_OUT/cont/leg3j.jsonl --bits=1024 --hmin=1e-14 > END_1024_hmin1e-14.txt 2>&1
echo "END 1024 1e-14 exit $?" >> s0_exit.txt
nice -n 10 python3 $F reachmax SPRITE_OUT/cont/leg3j.jsonl --bits=2048 --hmin=1e-14 > END_2048_hmin1e-14.txt 2>&1
echo "END 2048 1e-14 exit $?" >> s0_exit.txt
