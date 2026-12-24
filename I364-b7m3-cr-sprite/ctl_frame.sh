#!/bin/bash
cd ~/w364cr/solver/proof
R=$HOME/out364cr/cx/seg_cx_2e-9_0.00855.json
for a in "--set=base" "--set=base --mutate=rec1e-3" "--set=small" "--set=big"; do
  nice -n 10 $HOME/venv/bin/python b7_M3_complex_check.py frame --rec=$R $a | cut -c1-300; echo "  -> exit ${PIPESTATUS[0]}   [$a]"
done
