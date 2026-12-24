#!/bin/bash
# usage: frameM5.sh SEED : one box run with the qr perturbation (perturb_box_M2.py), then krawczyk on the whole box and on the sub-box
s=$1
. /home/nathan/Source/out-360s5/env.sh
F=$OUT/frame
date -u
REVIEW_PERTURB=qr REVIEW_SEED=$s $PY review_1079/perturb_box_M2.py box 5 --chart=$OUT/boxes/chart_M5_s2b.json --h=1e-16 --w=1e-24,1e-25 --out=$F/box_s$s.json --log=$F/box_s$s.log; echo "box s$s rc $?"
$PY certify_M2.py krawczyk --box=$F/box_s$s.json > $F/krawczyk_s$s.log 2>&1; echo "krawczyk s$s rc $?"; head -n 1 $F/krawczyk_s$s.log
$PY certify_M2.py krawczyk --box=$F/box_s$s.json --sub=1e-24,1e-30,1e-31 > $F/krawczyk_sub_s$s.log 2>&1; echo "krawczyk sub s$s rc $?"; head -n 1 $F/krawczyk_sub_s$s.log
date -u
