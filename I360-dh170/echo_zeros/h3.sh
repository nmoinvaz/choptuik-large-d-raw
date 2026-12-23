#!/bin/bash
# usage: h3.sh TAG BOXJSON CENTREFILE RP XIA : export6a, lemma 6a, then the swap and partial mutations
tag=$1; box=$2; cen=$3; rp=$4; xia=$5
. /home/nathan/Source/out-360z/env.sh
H=$OUT/h3; X=$(cat $cen)
$PY certify_M.py export6a --box=$box --out=$H/export6a_$tag.json; echo "export6a rc $?"
$PY lemma6_jump_M.py --M=3 --box=$H/export6a_$tag.json --x=$X --rp=$rp --xia=$xia --k=20 --save-B=$H/B_$tag.json --json=$H/lemma6a_$tag.json; echo "lemma6a rc $?"
$PY lemma6_jump_M.py --M=3 --box=$H/export6a_$tag.json --x=$X --rp=$rp --xia=$xia --k=20 --load-B=$H/B_$tag.json --mutate=partial; echo "partial rc $?"
$PY lemma6_jump_M.py --M=3 --box=$H/export6a_$tag.json --x=$X --rp=$rp --xia=$xia --k=20 --mutate=swap; echo "swap rc $?"
