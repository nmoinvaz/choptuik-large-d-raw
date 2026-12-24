#!/bin/bash
# points.sh D...: the second program's certificate at one D
O=/Users/nathan/Source/out-89
for D in "$@"; do
  $O/drive.sh box_$D nk_box_second.py interval 0 --cut=1 --pd=0 --J=72 --Jw=160 --L=151 --ratio=11/10 \
    --centre=$O/centre/e_$D.json.gz --out=$O/box/$D
done
