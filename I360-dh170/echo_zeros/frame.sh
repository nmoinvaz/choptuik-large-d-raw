#!/bin/bash
# usage: frame.sh TAG H W [R0] : six box runs with the frame perturbation (#1081), each then tested by krawczyk
tag=$1; h=$2; w=$3; [ -n "$4" ] && export CERTIFY_M_R0=$4
. /home/nathan/Source/out-360z/env.sh
export CERTIFY_M_R0=${4:-}; [ -z "$4" ] && unset CERTIFY_M_R0
F=$OUT/frame/$tag; mkdir -p $F
pt=$(ls $OUT/boxes/point_${tag}*.json | head -n 1)
for s in 1 2 3 4 5 6; do
  REVIEW_PERTURB=qr REVIEW_SEED=$s $PY review_1079/perturb_box.py box 3 --centre=data/A_M_refine_M3_${tag%@*}.json --use_out --h=$h --w=$w --out=$F/box_s$s.json --log=$F/box_s$s.log; echo "box s$s rc $?"
  $PY certify_M.py krawczyk --box=$F/box_s$s.json --point=${POINT:-$pt} > $F/krawczyk_s$s.log 2>&1; echo "krawczyk s$s rc $?"; head -n 1 $F/krawczyk_s$s.log
done
