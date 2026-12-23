#!/bin/bash
# h1b.sh TAG RP RO XIA : lemma S + old sector lemma at the centre, Z = XIA^2 (as lemma 6a's)
tag=$1; rp=$2; ro=$3; xia=$4
. /home/nathan/Source/out-360z/env.sh
P=$(cat $OUT/centre_$tag.txt)
Z=$($PY -c "from decimal import Decimal as D; print(D('$xia')**2)")
date -u
$PY lemma6_sector_M.py --M=3 --rp=$rp --rO=$ro --k=20 --box=1e-6 --Z=$Z --x=$P --json=$OUT/h1/lemma6_sector_M3_${tag}_rp$rp.json; echo "H1 $tag rp $rp rO $ro Z $Z rc $?"
$PY lemma6_sector_M.py --M=3 --rp=$rp --rO=$ro --k=20 --box=1e-6 --Z=$Z --x=$P --mutate=series --json=$OUT/h1/lemma6_sector_M3_${tag}_rp${rp}_mut.json; echo "H1 $tag rp $rp mutate=series rc $?"
date -u
