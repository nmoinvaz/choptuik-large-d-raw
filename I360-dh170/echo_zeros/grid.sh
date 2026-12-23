#!/bin/bash
# usage: grid.sh TAG  (TAG = e2, ez1, ez2): point run, then box + krawczyk for each (h, w) of the grid
arg=$1; shift
tag=${arg%@*}; sfx=""
if [ "$arg" != "$tag" ]; then export CERTIFY_M_R0=${arg#*@}; sfx=_r$CERTIFY_M_R0; fi
. /home/nathan/Source/out-360z/env.sh
B=$OUT/boxes
P=$($PY -c "import json;print(','.join(json.load(open('data/A_M_refine_M3_$tag.json'))['p_out']))")
echo "centre $P"
date -u
[ -s $B/point_$tag$sfx.json ] || $PY certify_M.py point 3 --p=$P --out=$B/point_$tag$sfx.json --log=$B/point_$tag$sfx.log; echo "point rc $?"
for hw in "$@"; do
  h=${hw%:*}; w=${hw#*:}
  n=${tag}${sfx}_h${h}_w${w}
  date -u
  $PY certify_M.py box 3 --centre=data/A_M_refine_M3_$tag.json --use_out --h=$h --w=$w --out=$B/box_$n.json --log=$B/box_$n.log; echo "box $n rc $?"
  $PY certify_M.py krawczyk --box=$B/box_$n.json --point=$B/point_$tag$sfx.json > $B/krawczyk_$n.log 2>&1; echo "krawczyk $n rc $?"
  grep "relative margins" $B/krawczyk_$n.log
done
date -u
