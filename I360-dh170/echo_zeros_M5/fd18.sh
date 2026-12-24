#!/bin/bash
# fd18.sh K : the four central-difference points of direction K at delta 1e-18
source /home/nathan/Source/out-360s5/env.sh
K=$1; D=${2:-1e-18}
for S in 1 -1 2 -2; do
  f=$OUT/fd18/M5_k${K}_s${S}.json
  [ -s $f ] || $PY certify_M2_fd.py run 5 --centre=data/A_M_refine_M5_s2b.json --use_out --k=$K --s=$S --delta=$D --out=$f
done
