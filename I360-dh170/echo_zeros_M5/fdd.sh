#!/bin/bash
# fdd.sh K DELTA DIR : the four central-difference points of direction K at step DELTA into $OUT/DIR
source /home/nathan/Source/out-360s5/env.sh
K=$1; D=$2; DIR=$3
mkdir -p $OUT/$DIR
for S in 1 -1 2 -2; do
  f=$OUT/$DIR/M5_k${K}_s${S}.json
  [ -s $f ] || $PY certify_M2_fd.py run 5 --centre=data/A_M_refine_M5_s2b.json --use_out --k=$K --s=$S --delta=$D --out=$f
done
